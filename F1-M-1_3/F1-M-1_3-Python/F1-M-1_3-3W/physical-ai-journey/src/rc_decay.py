import numpy as np
import math 
import matplotlib.pyplot as plt
from pathlib import Path

R = 1e4    # Direnç: 10 kΩ = 10.000 Ω
C = 100e-6 # Kondansatör: 100 µF = 0.0001 F
V0 = 3.3   # Başlangıç gerilimi: 3.3 V
TAU = R * C  # Zaman sabiti: τ = R * C

#IKINCI KISIM
ROOT = Path(__file__).resolve().parent.parent
PLOTS_DIR = ROOT / "plots"


def voltage(t):
    """ 
    t: zaman (saniye cinsinden)
    return: t anındaki kondansatör gerilimi (volt cinsinden)
    """
    return V0 * np.exp(-t / TAU)

def apply_ema(measurements, alpha):
    filtered_value = measurements[0]  # İlk ölçüm değeri ile başlat
    filtered_values = [filtered_value]  # Filtrelenmiş değerleri saklamak için liste

    for measurement in measurements[1:]:
        filtered_value = (alpha * measurement + (1 - alpha) * filtered_value)
        filtered_values.append(filtered_value)

    return np.array(filtered_values)

def plot_voltage(time_values, voltage_values, half_life):
    fig, (ax_left, ax_right) = plt.subplots(1, 2, figsize=(12, 4.5))
    ax_left.plot(time_values, voltage_values, label="V(t)")
    ax_left.set_title("RC Boşalması: Kondansatör Gerilimi vs Zaman")
    ax_left.set_xlabel("Zaman (s)")
    ax_left.set_ylabel("Kondansatör Gerilimi (V)")
    ax_left.grid()
    ax_left.axvline(x=half_life, linestyle='--', color='orange', label=f"Yarılanma Süresi = {half_life:.3f} s")
    ax_left.axhline(V0 / 2, linestyle='--', color='green', label=f"V0 / 2 = {V0 / 2:.3f} V")
    ax_left.legend()

    ax_right.plot(time_values, voltage_values, label="V(t)")
    ax_right.set_title("RC Boşalması: Kondansatör Gerilimi vs Zaman (log scale)")
    ax_right.set_xlabel("Zaman (s)")
    ax_right.set_ylabel("Kondansatör Gerilimi (V)")
    ax_right.grid()
    ax_right.axvline(x=half_life, linestyle='--', color='orange', label=f"Yarılanma Süresi = {half_life:.3f} s")
    ax_right.axhline(V0 / 2, linestyle='--', color='green', label=f"V0 / 2 = {V0 / 2:.3f} V")
    ax_right.set_yscale('log')
    ax_right.legend()

    fig.tight_layout()
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(PLOTS_DIR / "rc_decay.png", dpi=150)
    plt.show()


def plot_ema(time_values, true_values, noisy_values):
    slow = apply_ema(noisy_values, 0.1)
    fast = apply_ema(noisy_values, 0.5)

    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(time_values, noisy_values, alpha=0.4, label="Gürültülü ölçüm")
    ax.plot(time_values, true_values, linestyle="--", color="black", label="Gerçek V(t)")
    ax.plot(time_values, slow, label="EMA α = 0.1")
    ax.plot(time_values, fast, label="EMA α = 0.5")
    ax.set_title("Gürültülü RC ölçümü ve EMA filtresi")
    ax.set_xlabel("Zaman (s)")
    ax.set_ylabel("Kondansatör Gerilimi (V)")
    ax.grid()
    ax.legend()

    fig.tight_layout()
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(PLOTS_DIR / "rc_ema.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    t = np.linspace(0, 5 * TAU, 500)
    v = voltage(t)

    half_life = TAU * math.log(2)
    v_half = voltage(half_life)

    noise = np.random.normal(0, 0.05, size = len(v))  # Ortalama 0, standart sapma 0.05 olan gürültü
    noisy_voltage_values = v + noise  # Gürültülü gerilim değerleri

    print(f"τ = {TAU:.3f} s")
    print(f"Yarılanma süresi = {half_life:.3f} s")
    print(f"V(yarılanma) = {v_half:.3f} V")
    print(f"V0 / 2 = {V0 / 2:.3f} V")

    plot_voltage(t, v, half_life)

    plot_ema(t, v, noisy_voltage_values)

