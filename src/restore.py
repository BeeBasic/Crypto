import os
import zipfile
from crypto_utils import decrypt_file
from timelock import solve_timelock
from logger_setup import log_info
RESTORE_DIR = "data/restore"
TEMP_ZIP = "data/temp_restore.zip"


def restore_backup(enc_file, original_key, iterations=300000):
    print(f"[📂] Restore requested for: {enc_file}")

    # Step 1: Enforce time-lock delay
    solve_timelock(original_key, iterations)

    # Step 2: Decrypt backup
    decrypt_file(enc_file, TEMP_ZIP, original_key)

    # Step 3: Extract ZIP
    with zipfile.ZipFile(TEMP_ZIP, 'r') as z:
        z.extractall(RESTORE_DIR)

    # Step 4: Cleanup
    os.remove(TEMP_ZIP)
    log_info(f"Restore requested for {enc_file}")
    log_info("Time-lock solving started")
    log_info("Decryption completed")
    log_info("Files restored successfully")
    print(f"[✔] Files restored to: {RESTORE_DIR}")