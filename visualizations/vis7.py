# Example 2 - generate random distribution of size 2 by 3  with meanat and standard deviation  of 2

from numpy import random

x = random.normal (loc=1, scale=2, size=(2,3))

print(f"\n The random normal data distribution values with mean at 1 and Standard devaition of 2 are as follow: \n{x}\n")