# Logistic Distribution

"""
Logistic Distribution is used to describe growth.

It's used in machine learning in areas such as logistic regression .
neural network e.t.c

It has 3 parameters:
      a)loc - Mean (where the peak of the bell is. Defualt value is 0)
      b)scale - Standard  Deviation (The flatness of the distribution.Defualt value is 1)
      c)size - The shape of the returned array

The random .logistic()method is used for generating logistic distribution
"""
# Example 1 - draw 2 by 3 samples from a logistics distribution with mean at 1 and standard deviation at 2

from numpy import random

x= random.logistic(loc=1, scale=2, size=(2,3))

print(f"\nThe Logistics Distribution random values generated are as follows:\n\n{x}\n")
