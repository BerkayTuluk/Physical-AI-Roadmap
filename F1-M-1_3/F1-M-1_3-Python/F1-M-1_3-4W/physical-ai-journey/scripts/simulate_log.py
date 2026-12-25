"""Hafta 2: simüle sıcaklık ölçümleri üretip data/temperature_log.csv'ye ekler."""

import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

from physical_ai.stats import summarize

ROOT = Path(__file__).resolve().parent.parent
LOG_PATH = ROOT / "data" / "temperature_log.csv"
FIELDNAMES = ["timestamp", "temperature"]


def simulate_temperature(previous, noise=0.1, drift=0.05):
    """Bir önceki değerin etrafında küçük değişimlerle yeni değer üretir."""
    change = random.uniform(-drift, drift)  # yavaş değişim
    measurement_noise = random.gauss(0, noise)  # ölçüm gürültüsü
    return round(previous + change + measurement_noise, 2)


def generate_readings(n, start_temp):
    """n adet simüle sıcaklık ölçümü üretir, her biri 1 saniye arayla."""
    start_time = datetime.now()
    temperature = start_temp
    readings = []

    for i in range(n):
        timestamp = start_time + timedelta(seconds=i)
        temperature = simulate_temperature(temperature)
        readings.append(
            {
                "timestamp": timestamp.isoformat(timespec="seconds"),
                "temperature": temperature,
            }
        )

    return readings


def write_readings(readings, path):
    """Ölçümleri CSV'ye ekler. Başlık sadece dosya yeniyse yazılır."""
    path.parent.mkdir(exist_ok=True)
    is_new = not path.exists()

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if is_new:
            writer.writeheader()
        writer.writerows(readings)


if __name__ == "__main__":
    readings = generate_readings(100, 22.0)
    write_readings(readings, LOG_PATH)

    stats = summarize([r["temperature"] for r in readings])
    print(f"Yazılan ölçüm: {stats['count']}")
    print(f"Min: {stats['min']} °C")
    print(f"Maks: {stats['max']} °C")
    print(f"Ortalama: {stats['mean']:.2f} °C")
