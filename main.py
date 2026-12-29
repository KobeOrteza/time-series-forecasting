"""Forecast a synthetic monthly sales series from its previous 12 values."""
import numpy as np
from sklearn.linear_model import Ridge

rng = np.random.default_rng(1)
t = np.arange(120)
sales = 100 + 0.8 * t + 15 * np.sin(2 * np.pi * t / 12) + rng.normal(0, 3, len(t))
X = np.array([sales[i - 12:i] for i in range(12, len(sales))])
y = sales[12:]
model = Ridge().fit(X[:-24], y[:-24])
pred = model.predict(X[-24:])  # one step ahead over the last 24 months
print(f"model MAE          {np.abs(pred - y[-24:]).mean():.2f}")
print(f"same-as-last-year  {np.abs(X[-24:, 0] - y[-24:]).mean():.2f}")
