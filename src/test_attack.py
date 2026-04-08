from backup import create_backup
from attack_sim import simulate_delete_attack, simulate_overwrite_attack, simulate_instant_decrypt
from logger_setup import setup_logger
setup_logger()
# Step 1: Create backup
backup_file, key = create_backup("data/input", iterations=100000)

# Step 2: Attack attempts
simulate_delete_attack()
simulate_overwrite_attack()
simulate_instant_decrypt(backup_file)