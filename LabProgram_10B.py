import plotly.express as px
import pandas as pd

# 10b. Maps
# Fetching earthquake data
url = 'https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_month.csv'
data = pd.read_csv(url)
data = data.dropna(subset=['mag'])
data = data[data.mag >= 0]

fig_map = px.scatter_geo(data, lat='latitude', lon='longitude', color='mag',
                         hover_name='place', title='Earthquakes Around the World')
fig_map.show()