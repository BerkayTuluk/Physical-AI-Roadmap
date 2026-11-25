#with open("readings.txt", "w", encoding="utf-8") as f:
#    f.write("21.5\n22.0\n23.1\n22.8\n")

total = 0
count = 0

with open("readings.txt", "r", encoding="utf-8") as f:      # 1. hangi mod?
    for line in f:
        if line.strip():
            continue
        value = float(line.strip())                                   # 2. satırı nasıl temizlersin?
        total = total + value
        count = count + 1

if count == 0:
    print("Dosyada veri yok")
else:
    average = total / count                                         # 3. ortalama nasıl hesaplanır?
    print(f"Ortalama: {average:.2f}")