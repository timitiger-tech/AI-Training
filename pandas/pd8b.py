# Displaying the first 5 rows in a dataframe

import pandas as pd

df=pd.read_csv("pandas\\csvOne.csv")

print(f"\nThe following are the first 5 rows in the DataFrame:\n\n{df.head()}\n")