import matplotlib.pyplot as plt

categories = ['Science', 'Commerce', 'Arts', 'Literature']
values = [10, 25, 15, 30]

plt.bar(categories, values, color='m')

plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Bar Plot Example')

plt.show()
