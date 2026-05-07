# Difference between normal distribution and logistic distribution

"""
Both distri butions are almost identical because they share the same
parameters (loc, scale, size)

Logistic Distribution has more area under the tails, meaning it represents 
more posibility of occurances of an event further away

N/B: For higer value of scale (standard deviation), the normal and
logistics distribution are almost the same apart from the peak

This is illustrated below:
"""
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns 

data={
    "Normal Distribution":random .normal (scale=2, size=1000),
    "Logistic Distribution":random.logistic(size=1000)
}

sns.displot(data, kind="kde")

plt.show()