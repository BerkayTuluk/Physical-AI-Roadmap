import numpy as np


def apply_ema(measurements, alpha):
    """
    Applies Exponential Moving Average (EMA) smoothing to measurements.

    Args:
        measurements: A sequence of measurement values.
        alpha: Controls the smoothing level. A larger alpha reacts faster
               to new measurements, while a smaller alpha provides more smoothing.

    Returns:
        A NumPy array containing the filtered measurement values.
    """
    filtered_value = measurements[0]  # İlk ölçüm değeri ile başlat
    filtered_values = [filtered_value]  # Filtrelenmiş değerleri saklamak için liste

    for measurement in measurements[1:]:
        filtered_value = alpha * measurement + (1 - alpha) * filtered_value
        filtered_values.append(filtered_value)

    return np.array(filtered_values)
