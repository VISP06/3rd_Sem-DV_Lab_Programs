from bokeh.plotting import figure, show
from bokeh.models import ColumnDataSource, Title, Legend, LegendItem

# Sample data
x = [1, 2, 3, 4, 5]
y1 = [2, 5, 8, 6, 7]
y2 = [4, 6, 7, 5, 9]

p = figure(title="Line Graph with Annotations and Legends", x_axis_label="X-axis", y_axis_label="Y-axis")

source1 = ColumnDataSource(data=dict(x=x, y=y1))
source2 = ColumnDataSource(data=dict(x=x, y=y2))

line1 = p.line('x', 'y', source=source1, line_width=2, line_color="blue", legend_label="Line 1")
line2 = p.line('x', 'y', source=source2, line_width=2, line_color="red", legend_label="Line 2")

annotation = Title(text="Annotation Example", text_font_size="14px")
p.add_layout(annotation, 'above')

show(p)