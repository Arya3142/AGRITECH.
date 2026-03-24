import numpy as np
from sklearn.linear_model import LinearRegression

def train_and_predict(data):
    # Create time index
    data = data.copy()
    data["day"] = np.arange(len(data))

    X = data[["day"]]
    y = data["Modal_Price"]

    # Train model
    model = LinearRegression()
    model.fit(X, y)

    # Predict next 5 days
    future_days = np.arange(len(data), len(data) + 5).reshape(-1, 1)
    predictions = model.predict(future_days)

    return y.iloc[-1], predictions