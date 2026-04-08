from backup import create_backup
from logger_setup import setup_logger
setup_logger()
backup_file, key = create_backup("data/input", iterations=200000)

print("\nBackup File:", backup_file)
print("Original Key (TEMP):", key)