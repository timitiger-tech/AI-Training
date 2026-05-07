from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns 

data={
    "Normal Distribution":random .normal (scale=2, size=1000),
    "Logistic Distribution":random.logistic(size=1000),
    "Uniform Disribution":random.uniform(size=1000),
    "Poisson Distribution": random.poisson(lam=50, size=1000),
    "Binomial distribution": random.binomial(n=100, p=0.5, size=1000) 
}



sns.displot(data, kind="kde")

plt.show()