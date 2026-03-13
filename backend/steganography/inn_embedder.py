import torch
import torch.nn.functional as F
import numpy as np
import random
from torchvision import transforms
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .model_inn import INN
from .modules import ActNorm2d
from skimage.metrics import structural_similarity as ssim

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

IMG_SIZE = 128
MODEL_PATH = "models_weights/inn_gaussian_finetuned.pth"

SECRET_KEY = 1234
LAMBDA_KL = 5.0

NUM_PARTICLES = 8
NUM_ITER = 10
OPT_RATIO = 0.3


# ================================
# TEXT → BITS
# ================================
def bytes_to_bits(data):

    bits = []

    for byte in data:
        bits.extend([int(b) for b in format(byte, "08b")])

    return torch.tensor(bits, dtype=torch.float32, device=device)


# ================================
# METRICS
# ================================

def compute_psnr(img1, img2):

    mse = F.mse_loss(img1, img2).item()

    if mse < 1e-12:
        return 120

    return 10 * np.log10(1 / mse)

def compute_ssim(img1, img2):

    img1 = img1.squeeze().cpu().numpy()
    img2 = img2.squeeze().cpu().numpy()

    score = ssim(img1, img2, data_range=1)

    return score

def histogram_similarity(img1,img2):

    img1 = img1.squeeze().cpu().numpy()
    img2 = img2.squeeze().cpu().numpy()

    h1,_ = np.histogram(img1.flatten(),256,(0,1))
    h2,_ = np.histogram(img2.flatten(),256,(0,1))

    return np.corrcoef(h1,h2)[0,1]

def generate_heatmap(cover,stego):

    cover = cover.squeeze().cpu().numpy()
    stego = stego.squeeze().cpu().numpy()

    diff = np.abs(stego-cover)

    plt.figure(figsize=(4,4))
    plt.imshow(diff*20,cmap="hot")
    plt.axis("off")

    path = "heatmap.png"
    plt.savefig(path,bbox_inches="tight",pad_inches=0)
    plt.close()

    return path

def compute_kl(z1, z2):

    mu1, std1 = z1.mean(), z1.std()
    mu2, std2 = z2.mean(), z2.std()

    return (
        torch.log(std2/std1) +
        (std1**2 + (mu1-mu2)**2)/(2*std2**2) - 0.5
    ).item()


# ================================
# SENSITIVITY
# ================================

def compute_sensitivity(model, z):

    z = z.clone().detach().requires_grad_(True)

    img = model(z, reverse=True)

    loss = img.pow(2).mean()

    loss.backward()

    return torch.clamp(z.grad.abs().view(-1), 1e-6, 1e2)


# ================================
# BIT ALLOCATION
# ================================

def compute_bits_map(sensitivity):

    N = len(sensitivity)

    sorted_idx = torch.argsort(sensitivity)

    bits_map = torch.zeros(N, dtype=torch.int32, device=sensitivity.device)

    for rank, idx in enumerate(sorted_idx):

        r = rank / N

        if r < 0.50:
            bits_map[idx] = 4
        elif r < 0.80:
            bits_map[idx] = 3
        else:
            bits_map[idx] = 2

    return bits_map


# ================================
# EMBEDDING
# ================================

def embed_dynamic(z_flat, msg_bits, sensitivity, params):

    DELTA_BASE, USE_RATIO, ALPHA, DITHER = params

    z_embed = z_flat.clone()

    bits_map = compute_bits_map(sensitivity)

    msg_ptr = 0

    selected_idx = []
    delta_list = []
    bits_used = []

    sorted_idx = torch.argsort(sensitivity)

    latent_std = z_flat.std()

    for idx in sorted_idx:

        bits_per = int(bits_map[idx])

        if bits_per == 0:
            continue

        if msg_ptr + bits_per > len(msg_bits):
            break

        bits = msg_bits[msg_ptr:msg_ptr+bits_per]
        msg_ptr += bits_per

        sens = sensitivity[idx]

        s_min = sensitivity.min()
        s_max = sensitivity.max()

        s_norm = (sens - s_min) / (s_max - s_min + 1e-8)

        delta = DELTA_BASE * latent_std * (1 - s_norm)**ALPHA

        delta = torch.clamp(delta, 0.0005, 0.003)

        val = z_embed[idx]

        base = torch.round(val / ((2**bits_per) * delta))

        symbol = 0

        for b in bits:
            symbol = (symbol << 1) | int(b.item())

        torch.manual_seed(SECRET_KEY)

        noise = torch.randn(1, device=device) * (DITHER * delta)

        z_new = (2**bits_per) * delta * base + symbol * delta + noise

        z_embed[idx] = z_new

        selected_idx.append(int(idx.item()))
        delta_list.append(float(delta.item()))
        bits_used.append(bits_per)

    return z_embed, selected_idx, delta_list, bits_used


# ================================
# FITNESS
# ================================

def evaluate_particle(params, z_flat, z_shape, sensitivity, cover, model, opt_bits):

    z_emb_flat, selected_idx, delta_list, bits_used = embed_dynamic(
        z_flat, opt_bits, sensitivity, params
    )

    # reshape correctly using original latent shape
    z_emb = z_emb_flat.view(z_shape)

    with torch.no_grad():

        stego = model(z_emb, reverse=True)

        z_rec = model(stego)

    z_rec_flat = z_rec.view(-1)

    psnr = compute_psnr(cover, stego)

    kl = compute_kl(z_flat, z_emb_flat)

    return psnr - LAMBDA_KL * kl


# ================================
# QIPSO
# ================================

def run_qipso(z_flat, z_shape, sensitivity, cover, model, opt_bits):

    bounds = [
        (0.0005, 0.003),
        (0.5, 0.85),
        (0.2, 0.8),
        (0.01, 0.1)
    ]

    DIM = 4

    particles = [
        [random.uniform(*bounds[d]) for d in range(DIM)]
        for _ in range(NUM_PARTICLES)
    ]

    global_best = particles[0]
    global_score = -1e9

    for _ in range(NUM_ITER):

        for p in particles:

            score = evaluate_particle(
                p, z_flat, z_shape, sensitivity, cover, model, opt_bits
            )

            if score > global_score:

                global_score = score
                global_best = p

    return global_best


# ================================
# MAIN EMBED FUNCTION
# ================================

def embed_message(image_path, message):

    # Load model
    model = INN(
        image_shape=(128,128,1),
        hidden_channels=256,
        K=16,
        L=3
    )

    model.load_state_dict(
        torch.load(MODEL_PATH, map_location=device)
    )

    model = model.to(device)

    model.eval()

    for m in model.modules():

        if isinstance(m, ActNorm2d):
            m.inited = True


    cover_rgb = Image.open(image_path).convert("RGB")

# No resize needed (images already 128x128)

    cover_ycbcr = cover_rgb.convert("YCbCr")

    Y, Cb, Cr = cover_ycbcr.split()

    transform = transforms.ToTensor()

    cover = transform(Y).unsqueeze(0).to(device)


    with torch.no_grad():
        z = model(cover)

    z_shape = z.shape

    z_flat = z.view(-1)

    sensitivity = compute_sensitivity(model, z)

    bits_map = compute_bits_map(sensitivity)

    capacity = bits_map.sum().item()

    msg_bits = bytes_to_bits(message)

    if len(msg_bits) > capacity:
        raise ValueError("Message too large for this image")

    opt_bits = msg_bits[:int(len(msg_bits)*OPT_RATIO)]

    best_params = run_qipso(
        z_flat,
        z_shape,
        sensitivity,
        cover,
        model,
        opt_bits
    )


    z_emb_flat, selected_idx, delta_list, bits_used = embed_dynamic(
        z_flat,
        msg_bits,
        sensitivity,
        best_params
    )

    z_emb = z_emb_flat.view(z_shape)

    with torch.no_grad():

        stego = model(z_emb, reverse=True)


    stego_y = stego.squeeze().cpu().numpy()

    stego_y = (stego_y * 255).astype(np.uint8)

    stego_y = Image.fromarray(stego_y)


# Merge channels back
    stego_ycbcr = Image.merge("YCbCr", (stego_y, Cb, Cr))

# Convert back to RGB
    stego_image = stego_ycbcr.convert("RGB")

    stego_path = "stego.png"

    stego_image.save(stego_path)



    psnr = compute_psnr(cover,stego)

    ssim_score = compute_ssim(cover,stego)

    kl = compute_kl(z_flat,z_emb_flat)

    hist_sim = histogram_similarity(cover,stego)

    heatmap_path = generate_heatmap(cover,stego)


    metrics = {

    "psnr": psnr,
    "ssim": ssim_score,
    "kl": kl,
    "capacity": int(capacity),
    "hist_similarity": hist_sim,
    "heatmap": heatmap_path
}

    return stego_path,selected_idx,delta_list,bits_used,metrics

def bits_to_bytes(bits):

    # If already bytes, return directly
    if isinstance(bits, bytes):
        return bits

    # If tensor → convert
    if hasattr(bits, "cpu"):
        bits = bits.cpu().numpy()

    byte_list = []

    for i in range(0, len(bits), 8):

        byte = bits[i:i+8]

        val = 0

        for b in byte:
            val = (val << 1) | int(b)

        byte_list.append(val)

    return bytes(byte_list)

def extract_bits(z_flat, selected_idx, delta_list, bits_used):

    recovered_bits = []

    for i, idx in enumerate(selected_idx):

        idx = int(idx)
        delta = float(delta_list[i])
        bcount = int(bits_used[i])

        val = z_flat[idx]

        q = torch.floor((val / delta) + 0.5)

        symbol = int(q.item()) % (2 ** bcount)

        for j in reversed(range(bcount)):
            recovered_bits.append((symbol >> j) & 1)

    return torch.tensor(recovered_bits, device=z_flat.device)