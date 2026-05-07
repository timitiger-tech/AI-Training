# Data correlations

# finding relationships
"""

The corr()method caculates the relationships between each column
in a dataset
"""

# example 1

import pandas as pd 

df=pd.read_csv('pandas\\csvTwoA.csv')

df['Date']=pd.to_datetime(df["Date"], errors="coerce")

print("\nThe following are the correlations between the column in the csvTwoA.csv file in the dataset : \n")
print(df.corr())

"""
In the above example, the data field has been added in the correlation
using the to_date()method. Also note that the numeric_only=True 
parameter has been removed to include Date column in csvTwoA.csv file.
"""