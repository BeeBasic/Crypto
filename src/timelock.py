import hashlib
import time


def generate_timelock(key, iterations=500000):
    """
    Creates a time-locked version of the key using hash chaining
    """
    data = key

    for _ in range(iterations):
        data = hashlib.sha256(data).digest()

    return data


def solve_timelock(original_key, iterations=500000):
    """
    Simulates delay by recomputing the same hash chain
    """
    print(f"[⏳] Solving time-lock... This will take some time.")

    start = time.time()

    data = original_key

    for i in range(iterations):
        data = hashlib.sha256(data).digest()

        # optional progress print every 100k iterations
        if i % 100000 == 0 and i != 0:
            print(f"  progress: {i}/{iterations}")

    end = time.time()

    print(f"[✔] Time-lock solved in {round(end - start, 2)} seconds")

    return data

























