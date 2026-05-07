# Reading CSV(common separeted values) files 

"""
CSV files contain plain text and is one of the most well known 
that can be read by anyone

They provide a simple way to store big data sets
"""

# Example 1

import pandas as pd

df = pd.read_csv(r"pandas\\csvOne.csv")
print(f"\n The following is the Data from csvOne.csv file:\n\n{df.to_string()}")