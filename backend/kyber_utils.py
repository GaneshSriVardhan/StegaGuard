# # from pqcrypto.kem import ml_kem_768


# # def generate_kyber_keys(user_id):

# #     public_key, private_key = ml_kem_768.generate_keypair()

# #     return {
# #         "public_key": public_key.hex(),
# #         "private_key": private_key.hex()
# #     }


# # def kyber_encapsulate(pk):
# #     ciphertext, shared_key = ml_kem_768.encrypt(pk)
# #     return ciphertext, shared_key


# # def kyber_decapsulate(ciphertext, sk):
    
# #     shared_key = ml_kem_768.decrypt(ciphertext, sk)
# #     return shared_key

# from kyber_py.kyber import Kyber768
# import os

# # ■■■ Key Generation ■■■
# pk, sk = Kyber768.keygen()
# print("Public key size:", len(pk))       # 1184 bytes for Kyber768 / ML-KEM-768
# print("Private key size:", len(sk))      # 2400 bytes

# # ■■■ Encapsulation (Sender side) ■■■
# shared_key, ciphertext = Kyber768.encaps(pk)
# print("Ciphertext size:", len(ciphertext))    # 1088 bytes
# print("Shared key size:", len(shared_key))    # 32 bytes

# # ■■■ Decapsulation (Receiver side) ■■■
# recovered_key = Kyber768.decaps(sk, ciphertext)
# assert shared_key == recovered_key
# print("Key exchange successful!")

from kyber_py.kyber import Kyber768


# ■■■ Key Generation ■■■
def generate_kyber_keys(user_id):

    pk, sk = Kyber768.keygen()

    return {
        "public_key": pk.hex(),
        "private_key": sk.hex()
    }


# ■■■ Encapsulation (Sender side) ■■■
def kyber_encapsulate(pk):

    

    shared_key, ciphertext = Kyber768.encaps(pk)

    return ciphertext, shared_key


# ■■■ Decapsulation (Receiver side) ■■■
def kyber_decapsulate(ciphertext, sk):

    shared_key = Kyber768.decaps(sk, ciphertext)

    return shared_key