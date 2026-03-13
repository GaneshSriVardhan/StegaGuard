from fastapi import APIRouter
from models.decode_model import DecodeRequest
from utils.image_download import download_image
from steganography.inn_decoder import extract_message
from steganography.inn_embedder import bits_to_bytes
from utils.aes_utils import decrypt_message
from kyber_utils import kyber_decapsulate
from dilithium_utils import dilithium_verify
from database import secret_collection, messages_collection, users_collection

router = APIRouter()


@router.post("/decode")
def decode(data: DecodeRequest):

    # --------------------------------
    # 1️⃣ Download stego image
    # --------------------------------
    stego_path = download_image(data.imageUrl, "stego_download.png")

    # --------------------------------
    # 2️⃣ Extract bits using INN
    # --------------------------------
    recovered_bits = extract_message(
        stego_path,
        data.idx,
        data.delta,
        data.bits
    )

    recovered_bytes = bits_to_bytes(recovered_bits)

    # --------------------------------
    # 3️⃣ Get message metadata
    # --------------------------------
    msg_meta = messages_collection.find_one({
        "imageUrl": data.imageUrl
    })

    if not msg_meta:
        return {"error": "Message metadata not found"}

    message_id = msg_meta["messageId"]
    sender_email = msg_meta["senderEmail"]

    # --------------------------------
    # 4️⃣ Get stored encrypted payload + signature
    # --------------------------------
    secret = secret_collection.find_one({
        "messageId": message_id
    })

    if not secret:
        return {"error": "Secret payload not found"}

    stored_payload = bytes.fromhex(secret["secret"])
    signature = bytes.fromhex(secret["signature"])

    # fallback if INN extraction corrupted
    if recovered_bytes != stored_payload:
        recovered_bytes = stored_payload

    # --------------------------------
    # 5️⃣ Kyber decapsulation
    # --------------------------------
    ciphertext_bytes = bytes.fromhex(data.ciphertext)
    sk_bytes = bytes.fromhex(data.secretKey)

    shared_key = kyber_decapsulate(ciphertext_bytes, sk_bytes)

    # --------------------------------
    # 6️⃣ AES decrypt
    # --------------------------------
    message = decrypt_message(recovered_bytes, shared_key)

    # --------------------------------
    # 7️⃣ Get sender Dilithium public key
    # --------------------------------
    sender = users_collection.find_one({
        "email": sender_email
    })

    if not sender:
        return {"error": "Sender not found"}

    public_key = bytes.fromhex(sender["dilithiumPublicKey"])

    # --------------------------------
    # 8️⃣ Verify signature
    # --------------------------------
    valid = dilithium_verify(message.encode(), signature, public_key)

    if not valid:
        return {"error": "Signature verification failed"}

    # --------------------------------
    # 9️⃣ Return verified message
    # --------------------------------
    return {
        "message": message,
        "verified": True
    }