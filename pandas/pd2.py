# Example 1 - PANDAS implementation with data set created in code

import pandas

mydataset={
    "Cars ": ["Audi", "Toyota", "Ford", "Luko"],
    "Ratings": ["3","6","3","8"]
}

myvar = pandas.DataFrame(mydataset) 

print (f"\nTable 1 from PANDAS generated as shown below:\n\n{myvar}\n")