import random
import sys

import boston

if __name__ == "__main__":
    if len(sys.argv) == 2:
        # Set the seed using the command-line argument
        random.seed(int(sys.argv[1]))

for i in range(20):
    r = random.randint(1, 6)
    print(f"random value {i}: {r}")