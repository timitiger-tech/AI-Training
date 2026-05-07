# Plottting in PANDAS

"""
Pandas uses the plot() method to create visualizitions

Pyplot submodules of MatPlotLib library is used to
visualize the diagram on screen
"""

# Example 1 - Import pyplot from MatPlotLib library to visualize a DataFrame

import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv('pandas\\csvTwoA.csv')

df.plot()

plt.show()