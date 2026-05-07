# Standard Deviation

"""
This is a number that describes how spread out the values are.

A low Standard Deviation means that most of the numbers are close 
to the mean value

Ahigh Standard Deviation means hat the value is widely spread.
"""
# Example 2 - Standard Devation of speeds of seven identifyed cars

import numpy as np
speed = [86, 87, 88, 86, 87, 85, 86] 
speed2 = [32, 111, 138, 28, 59, 77, 97]

x=np.std(speed)
y=np.std(speed2)

print(f"\nThe speed of the first seven identifed cars is:\n\n\t{speed}")
print(f"The Standard Deviation is : {x}\n")

print(f"\nThe speed of the second seven identifed cars is:\n\n\t{speed2}")
print(f"The Standard Deviation is : {y}\n")

"""
The first result provides a Standard Deviation at approximately 0.9
which means that tne value is within the range of 0.9 of the mean value 
wich is 865.4.

The second results provides a Standard Deviation a t 37.84 this means 
that the value is within he range of the mean value or 77.4

From the scenarios above a low standard Deviation is shown 
in the first results, which is 0.9, as compared to 37.84, which 
shows a high standard devation 
"""