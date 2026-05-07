# Mean Median and Mode

"""
Mean - Average value 
Median - Mid value
Mode - The most common value 
"""

# Mean
"""
Example: The following are the different speeds recorded from cars:
    [99,86,87,88,111,86,103,87,94,78,77,85,86]
What is the mean value ?
"""
import numpy

ishowspeed = [99,86,87,88,111,86,103,87,94,78,77,85,86]

x = numpy.mean(ishowspeed)

print(f"\nThe speed of ishowspeeds car are as follows:\n\n{ishowspeed}")

print(f"the mean speed is : {x}\n")