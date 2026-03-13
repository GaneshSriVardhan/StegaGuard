from dilithium_py.dilithium import Dilithium2

dil = Dilithium2


# Key generation
def generate_dilithium_keys(user_id):

    pk, sk = dil.keygen()

    return {
        "public_key": pk.hex(),
        "private_key": sk.hex()
    }


# Sign encrypted payload
def dilithium_sign(message_bytes, sk):

    signature = dil.sign(sk, message_bytes)

    return signature


# Verify signature
def dilithium_verify(message_bytes, signature, pk):

    return dil.verify(pk, message_bytes, signature)