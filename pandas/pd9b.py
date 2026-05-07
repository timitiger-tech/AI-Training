# example 2 - Changing the original 

"""
To change the original Data we use the inplace= True argument of the dropna()method
"""

import pandas as pd 

df=pd.read_csv("pandas\\csvTwoA.csv")

df.dropna(inplace=True)


print(f"\nThe following is the DataFrame with null values removed and the original DataFrame changed:\n\n{df.to_string()}\n")