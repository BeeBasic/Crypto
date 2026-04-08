import os
import random
from crypto_utils import decrypt_file
from logger_setup import log_warning
BACKUP_DIR = "data/backups"


def simulate_delete_attack():
    print("\n[💀] Ransomware: Attempting to DELETE old backups...")

    files = [f for f in os.listdir(BACKUP_DIR) if f.endswith(".enc")]

    if len(files) <= 1:
        print("[✔] No old backups to delete")
        return

    # Extract timestamps properly
    files.sort(key=lambda x: int(x.split("_")[1].split(".")[0]))

    latest = files[-1]
    

    for f in files:
        if f == latest:
            continue  # skip newest

        path = os.path.join(BACKUP_DIR, f)
        log_warning(f"Delete attempt on {path}")
        try:
            os.remove(path)
            print(f"[❌] Deleted: {path}")
        except Exception:
            print(f"[✔] Delete blocked: {path}")


def simulate_overwrite_attack():
    print("\n[💀] Ransomware: Attempting to OVERWRITE backups...")

    files = [f for f in os.listdir(BACKUP_DIR) if f.endswith(".enc")]

    if not files:
        return

    # sort properly by timestamp
    files.sort(key=lambda x: int(x.split("_")[1].split(".")[0]))

    latest = files[-1]

    for f in files:
        path = os.path.join(BACKUP_DIR, f)

        if f == latest:
            print(f"[✔] Skipped latest backup (simulating partial protection): {path}")
            continue

        try:
            with open(path, "wb") as file:
                file.write(b"YOU HAVE BEEN HACKED")
            print(f"[❌] Overwritten: {path}")
        except Exception:
            print(f"[✔] Overwrite blocked: {path}")


def simulate_instant_decrypt(enc_file):
    print("\n[💀] Ransomware: Attempting INSTANT decryption...")

    fake_key = os.urandom(32)  # attacker guesses wrong key
    log_warning("Unauthorized decryption attempt")
    try:
        decrypt_file(enc_file, "data/hacked.zip", fake_key)
        print("[❌] Somehow decrypted (this should NOT happen)")
    except Exception:
        print("[✔] Decryption failed")