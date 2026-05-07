# Using Python Dictionaries as Series

"""
A dictionary is a ype of an array , just like a list
"""

# Examples 3

import pandas as pd

calories={
    "Mondays": 420,
    "Tuesdays":380,
    "Wednesdays":390,
    "Thursdays":300,
    "Fridays":200,
    "Saturdays":300,
    "Sundays":0
}

menudays={
    "Mondays":"ugali and eggs ",
    "Tuesdays":"Rice and Beans",
    "Wednesdays":"Chicken and chips",
    "Thursdays":"Rice with beef stew",
    "Fridays":"Minced meat with chapatis",
    "Saturdays":"Ugali and fish fillets",
    "Sundays":"Greek Salad"
}

myvar=pd.Series(calories)
myvar2=pd.Series(menudays)

print(f"\nThe following are the items from a dictonary:\n\n{myvar}\n")

print("----------------------------------------------------------------")

print(f"\nThe following are menu days for meals in school:\n\n{myvar2}\n")