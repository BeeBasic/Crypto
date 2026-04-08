import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# AES key size = 256 bits = 32 bytes
def generate_key():
    return AESGCM.generate_key(bit_length=256)

def encrypt_file(input_file, output_file, key):
    with open(input_file, 'rb') as f:
        data = f.read()

    aesgcm = AESGCM(key)

    # 12-byte nonce (standard for AES-GCM)
    nonce = os.urandom(12)

    encrypted = aesgcm.encrypt(nonce, data, None)

    # store nonce + ciphertext together
    with open(output_file, 'wb') as f:
        f.write(nonce + encrypted)

    print(f"[✔] Encrypted: {input_file} → {output_file}")


def decrypt_file(input_file, output_file, key):
    with open(input_file, 'rb') as f:
        file_data = f.read()

    nonce = file_data[:12]
    ciphertext = file_data[12:]

    aesgcm = AESGCM(key)

    decrypted = aesgcm.decrypt(nonce, ciphertext, None)

    with open(output_file, 'wb') as f:
        f.write(decrypted)

    print(f"[✔] Decrypted: {input_file} → {output_file}")