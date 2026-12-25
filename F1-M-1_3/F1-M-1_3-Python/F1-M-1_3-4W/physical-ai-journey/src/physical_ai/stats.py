def summarize(values):
    """
    Bir ölçüm listesinin özet istatistiklerini hesaplar.

    Hafta 1'deki analyze_temps ve Hafta 2'deki summarize fonksiyonlarının
    paket hali. Yuvarlama yapmaz; yuvarlama sunum işidir, script'te yapılır.

    Args:
        values: Sayılardan oluşan bir liste (örneğin sıcaklıklar, °C).

    Returns:
        "count", "min", "max" ve "mean" anahtarlarını içeren bir sözlük.

    Raises:
        ValueError: Liste boşsa.
    """
    if not values:
        raise ValueError("values must not be empty.")

    return {
        "count": len(values),
        "min": min(values),
        "max": max(values),
        "mean": sum(values) / len(values),
    }
