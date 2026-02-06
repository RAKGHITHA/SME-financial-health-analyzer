import numpy as np

def revenue_forecast(revenues, months=3):
    """
    Simple linear trend forecast
    """
    x = np.arange(len(revenues))
    y = np.array(revenues)

    coeffs = np.polyfit(x, y, 1)
    trend = np.poly1d(coeffs)

    future_x = np.arange(len(revenues), len(revenues) + months)
    forecast = trend(future_x)

    return forecast.round(0).tolist()
