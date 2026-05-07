# Histogram

"""
A histogram needs only one column; It shows the frequency of each iterval
"""
# Example 3

import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('pandas\\csvTwoA.csv')

df["Maxpulse"].plot(kind="hist")

plt.show()

