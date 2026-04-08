import os
import zipfile
import time
from crypto_utils import generate_key, encrypt_file
from timelock import generate_timelock
from logger_setup import log_info

BACKUP_DIR = "data/backups"
TEMP_ZIP = "data/temp_backup.zip"


def create_zip(input_folder, zip_path):
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(input_folder):
            for file in files:
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, input_folder)
                z.write(full_path, rel_path)

    print(f"[✔] Folder compressed → {zip_path}")


def create_backup(input_folder, iterations=1000000):
    # Step 1: Create ZIP
    create_zip(input_folder, TEMP_ZIP)

    # Step 2: Generate AES key
    key = generate_key()

    # Step 3: Create backup filename
    timestamp = int(time.time())
    enc_file = os.path.join(BACKUP_DIR, f"backup_{timestamp}.enc")

    # Step 4: Encrypt ZIP
    temp_enc = enc_file + ".tmp"
    encrypt_file(TEMP_ZIP, temp_enc, key)

    from storage import safe_store
    safe_store(temp_enc, enc_file)

    # Step 5: Create time-locked key
    locked_key = generate_timelock(key, iterations)

    # Step 6: Save metadata (NO RAW KEY)
    meta_file = enc_file + ".meta"

    with open(meta_file, "wb") as f:
        f.write(locked_key)

    # Step 7: Cleanup temp zip
    os.remove(TEMP_ZIP)

    log_info(f"Backup created: {enc_file}")
    print(f"[✔] Backup created: {enc_file}")
    print(f"[🔒] Key stored as time-locked hash")
    log_info("Encryption completed")
    log_info("Time-locked key generated")

    return enc_file, key  # returning key ONLY for testing (will remove later)