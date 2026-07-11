"""
Model Training Module
"""

from sklearn.linear_model import LinearRegression


def train_model(X_train, y_train):
    """
    Train Linear Regression Model
    """
    model = LinearRegression()
    model.fit(X_train, y_train)
    return model


def predict(model, X_test):
    """
    Predict House Prices
    """
    return model.predict(X_test)