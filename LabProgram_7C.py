import seaborn as sns
import matplotlib.pyplot as plt

# Load datasets
iris = sns.load_dataset("iris")
tips = sns.load_dataset("tips")

# c. KDE Plot
sns.kdeplot(iris["petal_length"], fill=True)
plt.title("KDE Plot of Petal Length")
plt.show()

