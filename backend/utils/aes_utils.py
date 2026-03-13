from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes


def encrypt_message(message, key):

    key = key[:32]

    nonce = get_random_bytes(8)   # IMPORTANT: 8 bytes

    cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)

    ciphertext = cipher.encrypt(message.encode())

    payload = nonce + ciphertext

    return payload


def decrypt_message(payload, key):

    key = key[:32]

    nonce = payload[:8]

    ciphertext = payload[8:]

    cipher = AES.new(key, AES.MODE_CTR, nonce=nonce)

    message = cipher.decrypt(ciphertext)

    return message.decode(errors="ignore")