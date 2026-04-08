import os
import shutil

BACKUP_DIR = "data/backups"


def safe_store(temp_file, final_path):
    """
    Prevent overwrite (append-only behavior)
    """
    if os.path.exists(final_path):
        raise Exception(f"[🚨] Attempt to overwrite existing backup blocked: {final_path}")

    shutil.move(temp_file, final_path)
    print(f"[✔] Stored safely: {final_path}")


def safe_delete(file_path):
    """
    Block deletion attempts
    """
    raise Exception(f"[🚨] Deletion blocked: {file_path}")


def detect_tampering(file_path):
    """
    Basic tamper detection
    """
    if not os.path.exists(file_path):
        print(f"[⚠] Possible ransomware activity: {file_path} missing!")
        return True
    return False    