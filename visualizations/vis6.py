# Normal distribution

"""
This is one of the most important distributions because it fits the 
probability distribution of many events. For example, IQ scores, heartbeatsand
height etc.

It has three parameter:
      a) loc - This is where the peak of the bell exists.
      b) scale (Standard devation) - How flat the graph distribution should be
      c) size - The shape of the returned array.
"""

# Example 1 - Generate a random Normal Distribution of size 2 by 3

from numpy import random

x = random .normal(size=(2,3))

print(f"\n The random normal distribution values for the 2 by 3 array are as follows : \n{x}\n")