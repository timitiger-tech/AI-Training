# Mean, Median, Mode

'''
Mean - Average Value.
Median - The Mid Point Value.
Mode - The most common value.
'''
# Example 1 - Assuming that we have registered a speed of 13 cars, calculate the mean, median and mode speed values.
import numpy as np
from scipy import stats

speed = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86]

x = np.mean(speed)
y = np.median(speed)
z = stats.mode(speed)

print(f'\nThe following are the speeds for 13 different cars:\n\t{speed}')
print(f'The mean (average) speed is : {x}')
print(f'The median speed is : {y}')
print(f'The mode speed is : {z}\n')