from crypto_utils import generate_key, encrypt_file, decrypt_file
from logger_setup import setup_logger
setup_logger()
key = generate_key()

encrypt_file("data/input/file1.txt", "data/input/file1.enc", key)
decrypt_file("data/input/file1.enc", "data/input/file1_dec.txt", key)