# Example 1 - Working with aliances in Pandas

import pandas as pd


mydataset={
    "Cars ": ["Audi", "Toyota", "Ford", "Luko"],
    "Ratings": ["3","6","3","8"]
}

myvar = pd.DataFrame(mydataset) 

print (f"\nTable 1 from PANDAS generated as shown below:\n\n{myvar}\n")