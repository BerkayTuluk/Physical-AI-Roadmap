import csv
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt

LOG_PATH = Path("data") / "temperature_log.csv"
PLOTS_DIR = Path("plots")

def read_log(path):
    tims = []
    temps = []

    with open(path, newline='', encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            tims.append(datetime.fromisoformat(row["timestamp"]))
            temps.append(float(row["temperature"]))
    return  tims, temps

def moving_average(values, k):
    """Son k değerin ortalamasını hesaplar. Sonuç listesi k-1 eleman daha kısadır."""
    result = []
    for i in range(k - 1, len(values)):
        window = values[i - k + 1 : i + 1]
        result.append(sum(window) / k)
    return result


def plot_timeseries(times, temps, k=10):
    """Ham sıcaklık ve k noktalı hareketli ortalamayı çizer, plots/ altına kaydeder."""
    smooth = moving_average(temps, k)

    plt.figure(figsize=(10, 4))
    plt.plot(times, temps, label="Ham ölçüm", alpha=0.5)
    plt.plot(times[k - 1:], smooth, label=f"Hareketli ortalama (k={k})")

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
    plt.xlabel("Sıcaklık (°C)")              # 1. x ekseninde ne var?
    plt.ylabel("Ölçüm sayısı")              # 2. y ekseninde ne var?
    plt.grid(True, alpha=0.3)

    PLOTS_DIR.mkdir(exist_ok=True)
    plt.savefig(PLOTS_DIR / "temperature_histogram.png", dpi=150, bbox_inches="tight")
    plt.show()

if __name__ == "__main__":
    times, temps = read_log(LOG_PATH)
    plot_timeseries(times, temps, k=10)
    plot_histogram(temps)