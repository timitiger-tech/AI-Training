# Using tail( method)

"""
The tail method returns  the last 5 rows in a DataFrame.
"""

import pandas as pd

df=pd.read_csv("pandas\\csvOne.csv")

print(f"The following are the last 5 rows in the DataFrame, includig headers:\n\n{df.tail()}\n")