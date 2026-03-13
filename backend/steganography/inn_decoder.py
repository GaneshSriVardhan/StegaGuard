import torch
from torchvision import transforms
from PIL import Image
from .model_inn import INN
from .modules import ActNorm2d
from .inn_embedder import extract_bits

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

IMG_SIZE = 128
MODEL_PATH = "models_weights/inn_gaussian_finetuned.pth"


def extract_message(image_path, idx, delta, bits):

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


    img_rgb = Image.open(image_path).convert("RGB")

    img_ycbcr = img_rgb.convert("YCbCr")

    Y, Cb, Cr = img_ycbcr.split()

    transform = transforms.ToTensor()

    stego = transform(Y).unsqueeze(0).to(device)

    with torch.no_grad():
        z = model(stego)

    z_flat = z.view(-1)

    rec_bits = extract_bits(
        z_flat,
        idx,
        delta,
        bits
    )

    return rec_bits