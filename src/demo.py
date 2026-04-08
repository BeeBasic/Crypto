from logger_setup import setup_logger
from backup import create_backup
from attack_sim import simulate_delete_attack, simulate_overwrite_attack, simulate_instant_decrypt
from restore import restore_backup

def run_demo():
    setup_logger()

    print("\n========== DEMO START ==========\n")

    # Step 1: Backup
    print("[1] Creating backup...")
    backup_file, key = create_backup("data/input", iterations=1000000)

    # Step 2: Attack simulation
    print("\n[2] Simulating ransomware attack...")
    simulate_delete_attack()
    simulate_overwrite_attack()
    simulate_instant_decrypt(backup_file)

    # Step 3: Restore
    print("\n[3] Attempting restore (with enforced delay)...")
    restore_backup(backup_file, key, iterations=1000000)

    print("\n========== DEMO COMPLETE ==========\n")


if __name__ == "__main__":
    run_demo()