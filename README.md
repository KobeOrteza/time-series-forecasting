# time-series-forecasting

Forecast a synthetic monthly sales series from its previous 12 values.

## How it works

Ridge regression on the previous 12 months, compared with the same-month-last-year baseline.

## Run

```bash
pip install -r requirements.txt
python main.py
python -m unittest
```

## Example output

```
model MAE          2.33
same-as-last-year  9.57
```

## Limitations

The series is synthetic and regular; real sales are harder. Forecasts are one month ahead.
