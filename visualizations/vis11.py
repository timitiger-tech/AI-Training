# Difference between Normal and Binomial Data Distribution

"""
The main difference between the two is that Normal 
Distrbution is continous (varies) while the Binomial 
Distribution is discrete(exact)

N/B: If there are enough data points binomial distribution will be similar
to normal distribution with certain loc or scale.

This is illustrated in this example:
"""

from numpy import random 
import matplotlib.pyplot as plt
import seaborn as sns

data={
    "Normal distribution ": random.normal(loc=50, scale=5, size=1000),
    "Binomial distribution": random.binomial(n=100, p=0.5, size=1000) 
}

sns.displot(data, kind="kde")

plt.show()