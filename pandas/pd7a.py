# Creating a JSON in Python

"""
JSON - Javascript object notation

JSON is a plain text, but has the format of an object.

It is well known in the world of progamming.

JSON objects have the same format as python dictinaries
That is:

JSON = Python Dictionaries

Python Dicionaries can be loaded directly in a Dataframe as shown below:
"""

# Example 1

import pandas as pd

data={
    "Duration":{
        "0":60,
        "1":60,
        "2":60,
        "3":45,
        "4":45,
        "5":60
    },
    "Pulse":{
        "0":110,
        "1":117,
        "2":103,
        "3":109,
        "4":117,
        "5":102
    },
    "Maxpulse":{
        "0":130,
        "1":145,
        "2":135,
        "3":175,
        "4":148,
        "5":127
        },
    
   "Calories":{
        "0":490,
        "1":479,
        "2":340,
        "3":282,
        "4":406,
        "5":300
    }  

}

df=pd.DataFrame(data)

print(f"\n The following is the data from a python dictionary:\n {df}\n ")