# Getting DataFrame Information

"""
To get more info about the data set, we use info() method
"""

import pandas as pd

df=pd.read_csv("pandas\\csvOne.csv")

print(f"\nThe following is the information of the DataFrame:\n\n{df.info()}\n")