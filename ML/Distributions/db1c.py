# Getting big Data Sets



# Example 1 - Creating a histogram from an array containing 250 random floats

import numpy as np
import matplotlib.pyplot as plt

x = np.random.uniform(0.0, 5.0, 100000)

plt.hist(x, 100)
plt.show()