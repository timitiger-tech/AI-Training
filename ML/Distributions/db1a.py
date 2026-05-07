# Getting big Data Sets

"""
To create big Data set for testing, the numpy module is used :
it comes with a number of methods to create random data sets 
of any size
"""

# Example 1 - Creating an array containing 250 random floats

import numpy as np

x = np.random.uniform(0.0, 5.0, 100)

print(f"\nThe following are 100 random floats between 0.0 and 0.5\n\n\t{x}\n")