from fastapi import APIRouter
from models.encode_model import EncodeRequest
from database import users_collection, messages_collection, secret_collection
from kyber_utils import kyber_encapsulate
from utils.image_download import download_image
from utils.cloudinary_upload import upload_image
from utils.aes_utils import encrypt_message
from steganography.inn_embedder import embed_message
from dilithium_utils import dilithium_sign

import uuid

router = APIRouter()

@router.post("/encode")
def encode(data: EncodeRequest):

    receiver = users_collection.find_one({"email": data.receiverEmail})

    if not receiver:
        return {"error": "Receiver not found"}

    message_id = str(uuid.uuid4())

    # -----------------------------
    # 1️⃣ Dilithium SIGN
    # -----------------------------
    signature = dilithium_sign(
    data.message.encode(),
    bytes.fromhex(data.secretKey)
)

    # -----------------------------
    # 2️⃣ Kyber Encryption
    # -----------------------------
    pk = bytes.fromhex(receiver["kyberPublicKey"])

    ciphertext, shared_key = kyber_encapsulate(pk)

    encrypted_msg = encrypt_message(data.message, shared_key)

    # -----------------------------
    # 3️⃣ Download Cover
    # -----------------------------
    cover_path = f"cover_{uuid.uuid4().hex}.png"

    cover_path = download_image(data.imageUrl, cover_path)

    # -----------------------------
    # 4️⃣ INN Steganography
    # -----------------------------
    stego_path, idx, delta, bits, metrics = embed_message(
        cover_path,
        encrypted_msg
    )

    # -----------------------------
    # 5️⃣ Upload Results
    # -----------------------------
    stego_url = upload_image(stego_path)

    heatmap_url = upload_image(metrics["heatmap"])

    # -----------------------------
    # 6️⃣ Store metadata
    # -----------------------------
    messages_collection.insert_one({

        "messageId": message_id,
        "senderEmail": data.senderEmail,
        "receiverEmail": data.receiverEmail,
        "imageUrl": stego_url,
        "ciphertext": ciphertext.hex(),
        "idx": idx,
        "delta": delta,
        "bits": bits

    })

    # -----------------------------
    # 7️⃣ Store secret values
    # -----------------------------
    secret_collection.insert_one({

        "messageId": message_id,
        "signature": signature.hex(),
        "secret": encrypted_msg.hex()

    })

    # -----------------------------
    # 8️⃣ Return results
    # -----------------------------
    return {

        "message": "Embedded successfully",

        "psnr": metrics["psnr"],
        "ssim": metrics["ssim"],
        "kl": metrics["kl"],
        "capacity": metrics["capacity"],
        "hist_similarity": metrics["hist_similarity"],

        "imageUrl": stego_url,
        "heatmap": heatmap_url,

    }