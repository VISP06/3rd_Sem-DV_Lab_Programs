import seaborn as sns
import matplotlib.pyplot as plt

# Load datasets
iris = sns.load_dataset("iris")
tips = sns.load_dataset("tips")

# b. Hexagon distribution
sns.jointplot(x="sepal_length", y="sepal_width", data=iris, kind="hex", color="b")
plt.show()
