# Data Cleaning

'''
This means fixing bad data in your data set.

Bad data could be:
    a) Empty cells
    b) Data in wrong format
    c) Wrong Data
    d) Duplicates
'''

# Example 1 - Cleaning Empty Cells by removing empty rows

import pandas as pd

df = pd.read_csv('pandas/csvTwoA.csv')

new_df = df.dropna()

print(f'\nThe following is the DataFrame with non-empty cells:\n\n{new_df.to_string()}\n')

'''
By defualt, the dropna() method returns aq new Dataframe
'''