# Display the maximum number of rows returned in the DataFrame

"""
Display_maxrows attributte returns the maximum number of rows
displayed in the Data Frame
"""

# Example 3 

import pandas as pd

pd.options.display.max_rows = 7

df = pd.read_csv("C:\\Users\\USER\\Desktop\\JAVA SCRIPT\\pandas\\csvOne.csv")

print(f"\n{df}\n")
print(f"\n The maximum number of returned per DataFrame : {pd.options.display.max_rows}")