import matplotlib.pyplot as plt
import numpy as np

grades = [75, 82, 92, 88, 70, 90, 85, 95, 70, 77, 93, 79, 81, 89, 86, 94, 73, 84, 91, 71]

plt.figure(figsize=(8, 6))
plt.hist(grades, bins=[70, 75, 80, 85, 90, 95, 100], edgecolor='black', alpha=0.7, color='skyblue')

plt.xlabel('Grades')
plt.ylabel('Frequency')
plt.title('Grade Distribution in a Class')

plt.xlim(70, 100)

plt.show() 
