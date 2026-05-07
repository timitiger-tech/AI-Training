# Removing Duplicates

"""
The first step in removal of removing data is by identifying it first
"""

# Discovering Duplicates

"""
Duplicate rows are rows that have been registered more than once
Looking at csvTwoA.csv in our projects, row thirteen and row fourteen
To discover duplicates we use the duplicated() method is used.
This method returns Boolean value for each row.
"""

import pandas as pd

df = pd.read_csv("pandas\\csvTwoA.csv")

print(f"\nThe followig DataFrames identifies duplicates in the Dta set:\n\n{df.duplicated()}\n")