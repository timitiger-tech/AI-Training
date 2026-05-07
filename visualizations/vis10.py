# Example 2 - Visualization of binomial Data  Distribution

from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns 

sns.displot (random.binomial (n=7, p=0.5, size=1000))

plt.show()