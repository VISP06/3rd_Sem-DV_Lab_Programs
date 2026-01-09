import seaborn as sns
import matplotlib.pyplot as plt

# Load datasets
iris = sns.load_dataset("iris")
tips = sns.load_dataset("tips")

# f. Box Plot
sns.boxplot(x="day", y="total_bill", data=tips)
plt.title("Box Plot: Total Bill by Day")
plt.show()
