from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

def train_model(data):

    X = data[
        [
            'Year',
            'Month',
            'Quarter',
            'Trend'
        ]
    ]

    y = data['Sales']

    split = int(
        len(data)*0.8
    )

    X_train = X[:split]

    X_test = X[split:]

    y_train = y[:split]

    y_test = y[split:]

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42
    )

    model.fit(
        X_train,
        y_train
    )

    pred = model.predict(
        X_test
    )

    mae = mean_absolute_error(
        y_test,
        pred
    )

    print(
        "MAE:",
        mae
    )

    return model