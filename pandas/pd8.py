# Analyzing DataFrames

"""
Veiwing the Data 

The most common method fot getting a quick overview of the DataFrames is by using the head method.
It returns the headers and a specific number of rows

"""

# Example 1

import pandas as pd

df=pd.read_csv("pandas\\csvOne.csv")

print(f"\nThe following are the numbers of top rows returned in the DataFrame:\n\n{df.head(4)}\n")