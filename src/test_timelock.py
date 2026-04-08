from crypto_utils import generate_key
from timelock import generate_timelock, solve_timelock
from logger_setup import setup_logger
setup_logger()
key = generate_key()

print("[*] Generating time-lock...")
locked = generate_timelock(key, iterations=1000000)#we can tune this param as per our need 

print("[*] Solving time-lock...")
result = solve_timelock(key, iterations=1000000)#we can tune this param as per our need 

print("\nMatch:", locked == result)