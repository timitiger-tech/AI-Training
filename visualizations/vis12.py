# poisson Distribution 

"""
This is a descrete distribution, just like binomial distribution.

It estimates how many times an event can happen ina specifed time.For
example, if someone eats food two times a day, what is the probability 
he will it thrice.

It has 2 parameters:
      a) Lam - Rate or known number  of occurances. For example, 2 for
      the above problem. 
      b)size - The shape of the returned array

The random.possion method is used to generate poisson data distributions
as shown bellow
"""

# Example 1 - genrate a random 1 by 10 dsitribution for occarance 2

from numpy import random

x= random.poisson(lam=2, size=10)

print (f"\nRandom 1 by 10 poisson distribution  for occurance 2 is: \n{x}\n")