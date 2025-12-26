import numpy as np

# Number of rolls
n = 1000

# Roll first die (values 1 to 6)
die1 = np.random.randint(1, 7, size=n)

# Roll second die (values 1 to 6)
die2 = np.random.randint(1, 7, size=n)

# Sum of both dice
total = die1 + die2

# Print first 10 results
print("Die 1:", die1[:10])
print("Die 2:", die2[:10])
print("Sum  :", total[:10])
