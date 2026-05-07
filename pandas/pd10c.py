# Replacing empty cells using mean mode and median

"""
mean-average value
mode-most repeated value in a range of values
median-middle value

A commom way to replace empty cells is to caculate in mode,mean or median value of the column in the DataFrame

# Pandas uses mean() mode() and median() methods to caculate the respective values from a specified column
"""

# Example 1

import pandas as pd

df=pd.read_csv("pandas\\csvTwoA.csv")

x=df['Calories'].mode()[0]

df.fillna({"Calories": x}, inplace=True)

print(f"\n The following is the DataFrame with NULL values replaced by mode:\n\n{df.to_string()}\n")