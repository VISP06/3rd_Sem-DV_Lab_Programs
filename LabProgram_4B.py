import matplotlib.pyplot as plt
import numpy as np

# Data
price = np.asarray([2.50, 1.23, 4.02, 3.25, 5.00, 4.40])
sales_per_day = np.asarray([34, 62, 49, 22, 13, 19])
profit = np.asarray([20, 35, 40, 20, 27.5, 15])

# Plot
plt.figure(figsize=(8,5))
plt.title("Sales vs Price with Profit")
plt.scatter(
            x=price,
            y=sales_per_day,
            s=profit * 20,        # marker area scaled by profit
            c='r',
            marker='*',
            edgecolor='b',
            linewidth=0.7,
            alpha=0.9
            )


plt.xlabel("Chocolate Price", fontsize=12)
plt.ylabel("Sales Per Day", fontsize=12)
plt.xticks(price)
plt.yticks(sales_per_day)
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()
