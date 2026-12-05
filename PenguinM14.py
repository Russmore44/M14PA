#Russell Thompson
#PenguinM14.py
#12/5/2026
#Numpy/Pandas/Matplotlib demonstration

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Sample Palmer Penguins data
species = ["Adelie", "Chinstrap", "Gentoo"]
counts = [151, 68, 123]

#------------------------------------------------
#Part 1: NumPy
#------------------------------------------------
#Example: Create a NumPy array
penguin_counts = np.array(counts)
total = np.sum(penguin_counts)
print("Total penguins:", total)

#TODO 1: Calculate the average using np.mean()
#Hint: np.mean() takes one argument, the array of values to average.
average = np.average(penguin_counts)

print("Average penguins:", average)

#------------------------------------------------
#Part 2: Pandas
#------------------------------------------------
#Example: Create a Pandas Dataframe
penguin_data = pd.DataFrame({
    "Species": species,
    "Count": counts
})

#Example: Display the Dataframe
print("\nPenguin Data")
print(penguin_data)
print("\nFirst two rows")
print(penguin_data[:2])

#TODO 2: Display the first two row using head()
#Hint: Head() takes one argument, the number of rows to display
#Call the method using dataframe_name.head(number_of_rows)
#and pass the result to the print() function.

#--------------------------------------------------
#Part 3: Matplotlib
#--------------------------------------------------
#Example: Create a bar chart
plt.bar(species, counts)

#TODO 3: Add the chart title
#Hint: plt.title() takes one argument, the chart title as a string.
#Call the function using plt.title("Chart Title").
plt.title("Palmer Penguins by Species")

#TODO 4: Label the horizontal axis as shown in the Expected Output
#Hint: plt.xlabel() takes one argument, the x-axis label as a string
#Call the function uing plt.xlabel("Axis Label").
plt.xlabel("Species")

#TODO 5:  Label the vertical axis as shown image in the Expected Output
#Hint: plt.xlabel() takes one argument, the x-axis label as a string
#Call the function using plt.xlabel("Axis Label").
plt.ylabel("Penguin Count")

#Display the chart
plt.show()
