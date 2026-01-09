import seaborn as sns
import matplotlib.pyplot as plt

# Load the Iris dataset
iris = sns.load_dataset("iris")

# Create a joint plot for sepal length and sepal width
# 'kind="reg"' adds a regression line to the plot
sns.jointplot(x="sepal_length", y="sepal_width", data=iris, kind="reg")

# Show the resulting window
plt.show()