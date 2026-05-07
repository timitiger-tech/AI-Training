# Scatter plot

"""
This is graph that deals with numbers only in both x and y axis

A scatter plot needs a x and y axis

"""
# Example 2 - Generate a scatter plot that will use Duration as the x axis and Calories as y axis
"""
include the x and y axis likes this:
x : "Duration", y : "Calories"
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('pandas\\csvTwoA.csv')

df.plot(kind='scatter', x='Duration', y='Calories')

plt.show()