from src.preprocessing import load_data
from src.model import train_model
from src.visualize import sales_trend

import matplotlib.pyplot as plt
import pandas as pd

# Load data
data = load_data(
    "data/Superstore.csv"
)

# Trend graph
sales_trend(data)

# Train model
model = train_model(data)

# Future prediction (next 12 months)

last_date = data[
    'Order Date'
].max()

future_dates = pd.date_range(
    start=last_date,
    periods=13,
    freq='ME'
)[1:]

future = pd.DataFrame()

future['Order Date'] = future_dates

future['Year'] = future[
    'Order Date'
].dt.year

future['Month'] = future[
    'Order Date'
].dt.month

future['Quarter'] = future[
    'Order Date'
].dt.quarter

future['Trend'] = range(
    len(data),
    len(data)+12
)

forecast = model.predict(

future[
[
'Year',
'Month',
'Quarter',
'Trend'
]

]

)

future['Forecast'] = forecast

print(
future[
[
'Order Date',
'Forecast'
]
]
)

# Forecast graph

plt.figure(
figsize=(12,6)
)

plt.plot(
data['Order Date'],
data['Sales'],
label='Historical Sales'
)

plt.plot(
future['Order Date'],
future['Forecast'],
label='Forecast'
)

plt.xlabel("Date")
plt.ylabel("Sales")

plt.title(
"Sales Forecasting"
)

plt.legend()

plt.xticks(
rotation=45
)

plt.savefig(
"outputs/forecast.png"
)

plt.show()

# Feature importance

importance = pd.DataFrame({

'Feature':
['Year','Month',
'Quarter','Trend'],

'Importance':
model.feature_importances_

})

print(importance)

plt.figure(
figsize=(8,5)
)

plt.bar(
importance['Feature'],
importance['Importance']
)

plt.title(
"Feature Importance"
)

plt.savefig(
"outputs/feature_importance.png"
)

plt.show()