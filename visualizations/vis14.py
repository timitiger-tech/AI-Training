# Difference between Nomral Distribution and Poisson Ditribution

"""
Normal Distribution is continous while poisson is exact

N/B: Similar to Binomial  D istribution ,poisson distribution 
# can be the same as normal distribution with certain stdev and mean 
"""

# Example 3 - visualization showing the difference between normal
# distribution and poisson distribution

from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns 

data={
    "Normal Distribuion": random.normal(loc=50, scale=7, size=1000),
    "Poisson Distribution": random.poisson(lam=50, size=1000) 
}

sns.displot(data, kind="kde")

plt.show()