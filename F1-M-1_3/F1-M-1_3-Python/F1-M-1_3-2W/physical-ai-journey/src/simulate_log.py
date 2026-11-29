import csv #CSV module
import random #SAYI module
from datetime import datetime, timedelta  #DATE module
from pathlib import Path #DOSYA YOLU module


LOG_PATH = Path("data") / "temperature_log.csv"
FIELDNAMES = ["timestamp", "temperature"]

def simulate_temperature(previous, noise=0.1, drift=0.05):
    """Bir önceki değerin etrafında küçük değişimlerle yeni değer üretir."""
    change = random.uniform(-drift, drift)       # yavaş değişim
    measurement_noise = random.gauss(0, noise)   # ölçüm gürültüsü
    return round(previous + change + measurement_noise, 2)

def generate_readings(n, start_temp):
    """n adet simüle sıcaklık ölçümü üretir, her biri 1 saniye arayla."""
    start_time = datetime.now()
    temperature = start_temp
    readings = []

    for i in range(n):
        timestamp = start_time + timedelta(seconds=i)
        temperature = simulate_temperature(temperature)
        readings.append({
            "timestamp": timestamp.isoformat(timespec="seconds"),
            "temperature": temperature,
        })

    return readings                                 # 4. ne döndürüyoruz?

def write_readings(readings, path):
    """Ölçümleri CSV'ye ekler. Başlık sadece dosya yeniyse yazılır."""
    path.parent.mkdir(exist_ok=True)       # data/ klasörünü oluştur
    is_new = not path.exists()         # 1. dosya daha önce yok muydu?

    with open(path, "a", newline="", encoding="utf-8") as f:   # 2. hangi mod?
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        if is_new:                            # 3. ne zaman başlık yazılır?
            writer.writeheader()
        writer.writerows(readings)               # 4. bütün listeyi tek seferde yaz

def summarize(readings):
    """Ölçümlerin adet, min, maks ve ortalamasını yazdırır."""
    temps = [r["temperature"] for r in readings]                                  # 1. sözlüklerden sadece sıcaklıklar

    print(f"Yazılan ölçüm: {len(temps)}")               # 2. kaç tane?
    print(f"Min: {min(temps)} °C")
    print(f"Maks: {max(temps)} °C")
    print(f"Ortalama: {round(sum(temps) / len(temps), 2)} °C")                 # 3. 2 ondalığa yuvarlanmış ortalama

if __name__ == "__main__":
    readings = generate_readings(100, 22.0)
    write_readings(readings, LOG_PATH)
    summarize(readings)