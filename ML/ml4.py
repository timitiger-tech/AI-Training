# Variance

"""
It indicates how spread values are .

If you take the square root of the Variance, you get
a standard deviation.

If you mutiply the standard deviation by itself, you get the 
variance
"""

# Steps of caculating variance

"""
1. Find the mean, which is;
    32+ 111+ 138+ 28+ 59+ 77+ 97 = / 7 = 77.4
2. For each value, find the difference from the mean, that is
    32 - 77.4 = -45.4
    111 - 77.4 = 33.6
    138 - 77.4 = 60.6
    28 - 77.4 = -49.4
    59 - 77.4 = -18.4
    77 - 77.4 = 0.4
    97 - 77.4 = 19.6
3. For each difference, find the square value.
    (-45.4)^2 = 45.4 * -45.4 = 2061.16
    (33.6)^2 = 33.6 * 33.6 = 1128.96
    (60.6)^2 = 60.6 * 60.6 = 3672.36
    (-49.4)^2 = -49.4 * -49.4 = 2440.36
    (-18.4)^2 = -18.4 * -18.4 = 338.56
    (-0.4)^2 = -0.4 * -0.4 = 0.16
    (19.6)^2 = 19.6 * 19.6 = 384.16
4. You will get the variance, which is the average number of the 
squared differences.
    (2061.16 + 1128.96 + 3672.36 + 2440.36 + 338.56 + 0.16 + 
    384.16) / 7 = 1432.2

Numpy has a method called var() that caculates the variance.
"""

import numpy as np

speed = [32, 111, 138, 28, 59, 77, 97]

x = np.var(speed)
y = np.mean(speed)

print(f"\nhe registered speed for the following vehicles is:\n\n\t{speed}")
print(f"The mean speed for the 7 vehicles is:\t{y}")
print(f"The variance is:\t{x}\n")