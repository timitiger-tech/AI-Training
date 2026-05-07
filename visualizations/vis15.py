# Uniform Disttribution 

"""
Used to describe a probality where every event has equal chances of
occuring. For example, generation of random numbers.

It has 3 paremeter:
      a)low - lower bound (Default is 0.0)
      b)high - upper bound (Default is 1.0)
      c)size - The shape of the returned array

The random.uniform()method is used for generating uniform distributions.
"""

# Example 1 - create a 2 by 3 uniform distribution sample

from numpy import random 

x=random.uniform(size=(2,3))

print(f"\nThe Uniform Distribution values generated are as follows:\n\n{x}\n")