# Scipy Omptimizers

"""
Theses are a set of procedures defined in SciPy that either find the minmum value 
of a function or the root of an equation.
"""

# Opmtimizing Functions

"""
The algorithims in machine learning are a complex eequation that needs to be minimized 
with the help of given data.
"""

# Roots of an equation 

"""
Numpy is capable of finding roots linear equations but not non-linear
To find yhe root we use omptimize.root.

Omptimize .root has the following parameters :
    a) fun - A function representing an equation
    b) x0 - An initial guess for the root

The actual function return with a solution.
The actual solution given under the returned object.

"""
# Example 1

from scipy.optimize import root
from math import cos

def eq(x):
    return x + cos(x)

myroot = root(eq, 0)

print(f"\nThe root of x + cos(x) is : {myroot.x}\n")