import pandas as pd
import numpy as np
from sklearn.datasets import load_boston
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.metrics import mean_squared_error
# Linear Regression – Boston Housing
boston = load_boston()
X = boston.data[:, 5].reshape(-1, 1) # RM feature
y = boston.target
lr = LinearRegression()
lr.fit(X, y)
y_pred = lr.predict(X)
print("Linear Regression MSE:", mean_squared_error(y, y_pred))
# Polynomial Regression – Auto MPG
df = pd.read_csv("auto-mpg.csv")
df.dropna(inplace=True)
X = df[['horsepower']]
y = df['mpg']
poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)

model = LinearRegression()
model.fit(X_poly, y)
y_poly_pred = model.predict(X_poly)
print("Polynomial Regression MSE:", mean_squared_error(y, y_poly_pred))