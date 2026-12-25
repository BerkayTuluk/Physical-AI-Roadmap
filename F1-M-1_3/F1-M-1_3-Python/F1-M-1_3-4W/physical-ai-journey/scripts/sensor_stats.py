"""Hafta 1: rastgele sıcaklık üretip özet istatistiklerini yazdırır."""

import random

from physical_ai.stats import summarize


def generate_temps(n=50, low=20, high=25):
    """low ile high arasında n adet rastgele sıcaklık (°C) üretir."""
    return [round(random.uniform(low, high), 2) for _ in range(n)]


if __name__ == "__main__":
    temps = generate_temps()
    stats = summarize(temps)

    print(f"Ölçüm sayısı: {stats['count']}")
    print(f"Min: {stats['min']} °C")
    print(f"Maks: {stats['max']} °C")
    print(f"Ortalama: {stats['mean']:.2f} °C")
