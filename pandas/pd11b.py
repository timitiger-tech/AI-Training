# Example 2 - Removing Duplicates

"""
To remove duplicate entries in a data set, we use the drop_duplicated()method 

N/B:THe inplace=True argument will ensure that the drop_duplicates() method
does not return anew DataFrame, but will remove all the duplicates from the
original DataFrame.
"""

import pandas as pd

df=pd.read_csv('pandas\\csvTwoA.csv')

df.drop_duplicates(inplace=True)

print(f"\nThe following is the DataFrame without duplicates:\n\n{df.to_string()}\n")