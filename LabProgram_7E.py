import seaborn as sns
import matplotlib.pyplot as plt

# Load datasets
iris = sns.load_dataset("iris")
tips = sns.load_dataset("tips")

# e. Pair Plot
sns.pairplot(iris, hue="species")
plt.show()
