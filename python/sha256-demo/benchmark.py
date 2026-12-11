import hashlib
import time
import sys

from state_detector import hash_state

state = "XO..X.O.."
iterations = 100000

#Measure hashing performance

start = time.perf_counter()

for _ in range(iterations):
    hash_state(state)


end = time.perf_counter()

elapsed = end - start


print("Iterations", iterations)
print(f"Elapsed time : {elapsed:.6f} seconds")
print(f"Hashes per second: {iterations/elapsed:,.0f}")


#Compare memory consumption.

raw_digest = hash_state(state)
hex_digest = hashlib.sha256(state.encode()).hexdigest()


print("\nMemory comparison:")
print("Orifinal state:", sys.getsizeof(state), "bytes")
print("Raw digest:", sys.getsizeof(raw_digest), "bytes")
print("Hex digest:", sys.getsizeof(hex_digest), "bytes")


