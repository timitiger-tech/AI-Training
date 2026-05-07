# Binomial Data Distribution

"""
This is an Discrete Distribution that describes the out come of binary
scenarios. For example , Toss of a coin can either be  Heads or Tails.

it has 3 parameters:
      a)n - Number of trials
      b)p - Probabilty of occurance of each trial. For example, a coin's
            toss of 0.5 each
      c)size - The shape f the returned array.

The random.binomial() methods is used to generate binomial data distributions.
"""

# Example 1 - G iven trials for a coin's toss with a probability of 0.5 each, generate 10 data points


from numpy import random

x = random.binomial(n=10, p=0.5, size=10)

print(f"\n The 10 numbers generated for data points with a probability of 0.5 are as follows: \n{x}\n")