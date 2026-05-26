import pandas as pd

def load_data(path):

    df = pd.read_csv(
        path,
        encoding='latin1'
    )

    df['Order Date'] = pd.to_datetime(
        df['Order Date']
    )

    df = df.sort_values(
        'Order Date'
    )

    monthly = df.groupby(
        pd.Grouper(
            key='Order Date',
            freq='ME'
        )
    )['Sales'].sum().reset_index()

    monthly['Year'] = monthly[
        'Order Date'
    ].dt.year

    monthly['Month'] = monthly[
        'Order Date'
    ].dt.month

    monthly['Quarter'] = monthly[
        'Order Date'
    ].dt.quarter

    monthly['Trend'] = range(
        len(monthly)
    )

    return monthly