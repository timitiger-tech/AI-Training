# Data frames

"""
Data frames are usualy tables; They organize data in tables consisting of
rows and columns

Series are the table column; Data frame are the table
"""

import pandas as pd

data={
    "calories":[420, 380, 390],
    "Duration":[50, 40, 45]
}

myvar = pd.DataFrame(data)

print (f"\nThe following is data from a DataFrame:\n\n{myvar}\n")