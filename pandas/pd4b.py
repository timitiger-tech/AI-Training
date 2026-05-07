# Labels

"""
They access a specified row

They can be create through the index argument as follows:
"""

# Example 2

import pandas as pd

a=[1, 2, 3]

myvar=pd.Series(a, index=["x","y","z"])

print(f"\n{myvar}\n")