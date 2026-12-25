"""Hafta 2: data/temperature_log.csv'yi okuyup zaman serisi ve histogram çizer."""

import csv
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt

from physical_ai.filters import moving_average

ROOT = Path(__file__).resolve().parent.parent
LOG_PATH = ROOT / "data" / "temperature_log.csv"
PLOTS_DIR = ROOT / "plots"


def read_log(path):
    """CSV log dosyasını okuyup (zamanlar, sıcaklıklar) listelerini döndürür."""
    times = []
    temps = []

    with open(path, newline="", encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            times.append(datetime.fromisoformat(row["timestamp"]))
            temps.append(float(row["temperature"]))
    return times, temps


def plot_timeseries(times, temps, k=10):
    """Ham sıcaklık ve k noktalı hareketli ortalamayı çizer, plots/ altına kaydeder."""
    smooth = moving_average(temps, k)

    plt.figure(figsize=(10, 4))
    plt.plot(times, temps, label="Ham ölçüm", alpha=0.5)
    plt.plot(times[k - 1 :], smooth, label=f"Hareketli ortalama (k={k})")

    plt.title("Simüle sıcaklık ölçümü")
    plt.xlabel("Zaman")
    plt.ylabel("Sıcaklık (°C)")
    plt.grid(True)
    plt.legend()
    plt.gcf().autofmt_xdate()

    PLOTS_DIR.mkdir(exist_ok=True)
    plt.savefig(PLOTS_DIR / "temperature_timeseries.png", dpi=150, bbox_inches="tight")
    plt.show()


def plot_histogram(temps, bins=20):
    """Sıcaklıkların dağılımını çizer, plots/ altına kaydeder."""
    plt.figure(figsize=(6, 4))
    plt.hist(temps, bins=bins, edgecolor="black")

    plt.title("Sıcaklık dağılımı")
    plt.xlabel("Sıcaklık (°C)")
    plt.ylabel("Ölçüm sayısı")
    plt.grid(True, alpha=0.3)

    PLOTS_DIR.mkdir(exist_ok=True)
    plt.savefig(PLOTS_DIR / "temperature_histogram.png", dpi=150, bbox_inches="tight")
    plt.show()


if __name__ == "__main__":
    times, temps = read_log(LOG_PATH)
    plot_timeseries(times, temps, k=10)
    plot_histogram(temps)
