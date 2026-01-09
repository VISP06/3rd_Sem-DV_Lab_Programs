import seaborn as sns
import matplotlib.pyplot as plt

# Load datasets
iris = sns.load_dataset("iris")
tips = sns.load_dataset("tips")

# h. Bar Plot
sns.set_palette("pastel")
sns.barplot(x="day", y="total_bill", data=tips, errorbar=None)
plt.title("Customized Bar Plot")
plt.show()