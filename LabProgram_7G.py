import seaborn as sns
import matplotlib.pyplot as plt

# Load datasets
iris = sns.load_dataset("iris")
tips = sns.load_dataset("tips")

# g. Regression Plot
sns.lmplot(x="total_bill", y="tip", data=tips)
plt.title("Regression Plot: Bill vs Tip")
plt.show()

