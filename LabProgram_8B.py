from bokeh.plotting import figure, show, output_file
from bokeh.layouts import layout
import random
import numpy as np

x = list(range(1, 11))
y1 = [random.randint(1, 10) for i in x]
y2 = [random.randint(1, 10) for i in x]

p1 = figure(title="Line Plot", width=400, height=300)
p1.line(x, y1, line_width=2, line_color="blue")

p2 = figure(title="Scatter Plot", width=400, height=300)
p2.scatter(x, y2, size=10, color="red", marker="circle")

p3 = figure(title="Bar Plot", width=400, height=300)
p3.vbar(x=x, top=y1, width=0.5, color="green")

p4 = figure(title="Histogram", width=400, height=300)
hist, edges = np.histogram(y1, bins=5)
p4.quad(top=hist, bottom=0, left=edges[:-1], right=edges[1:], fill_color="purple", line_color="black")

l = layout([[p1, p2], [p3, p4]])
output_file("bokeh_plots.html")
show(l)