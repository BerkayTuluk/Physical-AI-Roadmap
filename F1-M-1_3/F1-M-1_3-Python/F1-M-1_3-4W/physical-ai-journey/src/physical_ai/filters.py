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


def moving_average(values, k):
    """
    Son k değerin ortalamasını alan basit hareketli ortalama.

    Hafta 2'deki plot_log.py'den taşındı.

    Args:
        values: Ölçüm değerlerinden oluşan bir liste.
        k: Pencere genişliği (kaç değerin ortalaması alınacağı), en az 1.

    Returns:
        Ortalamalardan oluşan bir liste. Uzunluğu len(values) - k + 1'dir,
        yani girişten k - 1 eleman kısadır.

    Raises:
        ValueError: k 1'den küçükse.
    """
    if k < 1:
        raise ValueError("k must be at least 1.")

    result = []
    for i in range(k - 1, len(values)):
        window = values[i - k + 1 : i + 1]
        result.append(sum(window) / k)
    return result
