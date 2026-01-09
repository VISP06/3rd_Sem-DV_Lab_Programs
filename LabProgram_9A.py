import plotly.graph_objects as go
import plotly.express as px
import numpy as np

# i) 3D Surface Plot
x_range = np.linspace(-5, 5, 100)
y_range = np.linspace(-5, 5, 100)
X, Y = np.meshgrid(x_range, y_range)
Z = np.sin(np.sqrt(X**2 + Y**2))

fig1 = go.Figure(data=[go.Surface(z=Z, x=x_range, y=y_range)])
fig1.update_layout(title='3D Surface Plot')
fig1.show()

# ii) 3D Scatter Plot
df = px.data.iris()
fig2 = px.scatter_3d(df, x="petal_length", y="petal_width", z="sepal_length", 
                     color="species", title="3D Scatter Plot of Iris Dataset")
fig2.show()