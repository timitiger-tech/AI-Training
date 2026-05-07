# Getting big Data Sets



# Example 1 - Creating a histogram from an array containing 250 random floats

import numpy as np
import matplotlib.pyplot as plt

x = np.random.uniform(1100, 2000, 250)

plt.hist(x, 5)
plt.show()