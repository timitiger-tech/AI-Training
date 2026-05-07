# Replacing NULL Values

"""
The fillna() method enables us to replace empty cells with new data

The advantage of this is that you don't need to delete the rows because some empty 
cells
"""

import pandas as pd 

df=pd.read_csv("pandas\\csvTwoA.csv")

print(f"\nThe following is a new DataFrame after replacing NULL entries with new ones:\n\n{df.to_string()}\n")