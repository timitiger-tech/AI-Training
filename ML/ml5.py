# Percentiles

"""
They are used in statistics to return a number that describes 
the value that are given percent of value are lower than.

For example; given an array that contaians the ages of every person 
in a particular neigbourhood ;
    [5, 31, 43, 48, 50, 41, 7, 11, 15, 39, 80, 82, 32, 2, 8, 
    6, 25, 36, 27, 61, 31]
What is the 75th Percentile ?
"""
# Example 1 - Using Numpy's percentile() method

import numpy as np

ages = [5, 31, 43, 48, 50, 41, 7, 11, 15, 39, 80, 82, 32, 2, 8, 6, 25, 36, 27, 61, 31]

x = np.percentile(ages, 25)
y = np.percentile(ages, 50)
z = np.percentile(ages, 75)
a = np.percentile(ages, 90)

print('\nThe percentile values are as follows:\n')
print(f'\t25th Percentile : {x}')
print(f'\t50th Percentile : {y}')
print(f'\t75th Percentile : {z}')
print(f'\t90th Percentile : {a}\n')