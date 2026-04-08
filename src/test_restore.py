from backup import create_backup
from restore import restore_backup
from logger_setup import setup_logger
setup_logger()
# Step 1: Create backup
backup_file, key = create_backup("data/input", iterations=200000)

# Step 2: Restore (WITH delay)
restore_backup(backup_file, key, iterations=200000)