from storage import safe_delete
from logger_setup import setup_logger
setup_logger()
try:
    safe_delete("data/backups/backup_1775579915.enc")
except Exception as e:
    print(e)
