import plotly.express as px
import pandas as pd

# 10a. Time Series
df_stocks = px.data.stocks()
fig_line = px.line(df_stocks, x="date", y=df_stocks.columns[1:], title='Stock Time Series')
fig_line.show()
