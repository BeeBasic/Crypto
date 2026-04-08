import time
from timelock import solve_timelock
from crypto_utils import generate_key

key = generate_key()

start = time.time()
solve_timelock(key, iterations=100000000)
print("Time:", time.time() - start)