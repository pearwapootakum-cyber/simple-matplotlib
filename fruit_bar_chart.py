import matplotlib.pyplot as plt

# List of fruit names
fruits = ['apple', 'blueberry', 'cherry', 'orange']

# Number of each fruit
counts = [40, 100, 30, 55]

# Create a bar chart to show fruit supply
plt.bar(fruits, counts, color=['red', 'blue', 'red', 'orange'])

# Set the y-axis label
plt.ylabel('fruit supply')

# Set the title of the graph
plt.title('Fruit supply')

# Display the graph
plt.show()
