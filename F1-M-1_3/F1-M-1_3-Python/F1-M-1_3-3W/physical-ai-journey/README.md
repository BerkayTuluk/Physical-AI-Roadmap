# Week 3: Clean Python and First Steps on Real ESP32 Hardware

Part of my [Physical AI roadmap](../../../../README.md). This week I moved from single scripts to a
structured Python package, and programmed a real ESP32 board for the first time.

## What's inside

```
physical-ai-journey/
├── src/
│   ├── robot/              # Python package: sensors, motors, robot, errors, readings
│   ├── demo_robot.py       # uses the package: drive, turn, read sensors
│   ├── demo_errors.py      # faulty sensor, error handling, safe stop with finally
│   ├── rc_decay.py         # RC discharge simulation, log-scale plot, EMA filter
│   ├── matmul.py           # matrix multiplication in pure Python
│   └── matmul_benchmark.py # pure Python vs NumPy: correctness and speed
├── firmware/               # MicroPython code running on the ESP32
│   ├── blink.py
│   ├── button_count.py
│   ├── pot_read.py
│   └── io_station.py
├── plots/
└── docs/images/
```

## 1. A small robot package (OOP)

`src/robot/` models a simple two-wheeled robot:

- **Inheritance:** `TemperatureSensor` and `LightSensor` extend a `Sensor` base class. `ServoMotor` extends `Motor`.
- **Composition:** a `Robot` *has* two motors and a list of sensors, and delegates work to them.
- **Safety limits:** motor speed and servo angle are clamped to their valid range.
- **Dataclass:** every reading is an immutable, timestamped `SensorReading`.
- **Custom exceptions:** `SensorDisconnectedError` and `ReadingOutOfRangeError` share a `SensorError` base.

`demo_errors.py` reads a deliberately faulty sensor. Implausible values are skipped, short
disconnections are tolerated, and after three disconnections in a row the mission stops with an
error. The motors are always stopped in a `finally` block, before the error is raised.

```bash
cd src
python demo_robot.py
python demo_errors.py
```

## 2. Exponential decay and filtering

`rc_decay.py` simulates an RC circuit discharging (τ = RC = 1 s) and checks that the voltage
reaches half its starting value at τ · ln 2 ≈ 0.693 s.

![RC discharge, linear and log scale](plots/rc_decay.png)

On a logarithmic y-axis the exponential curve becomes a straight line.

![Noisy signal and EMA filter](plots/rc_ema.png)

An exponential moving average (EMA) smooths sensor noise. A small α gives a smooth but delayed
signal; a larger α follows changes quickly but lets more noise through.

## 3. ESP32 with MicroPython

First time on real hardware: CP2102 driver, flashing MicroPython with `esptool`, connecting with
Thonny, and blinking an LED.

`firmware/io_station.py` combines everything in one non-blocking loop:

- **Digital input:** a button (internal pull-up, edge detection, non-blocking debounce) toggles the LED.
- **Analog input:** a potentiometer is read with the ADC (11 dB attenuation) and smoothed with an EMA.
- **PWM:** the filtered value sets the LED brightness directly (both use the 0–65535 range).
- **Serial output:** a CSV line every 200 ms: `time_ms,raw_adc,filtered_adc,led_state,duty_cycle`.

![ESP32 circuit](docs/images/io_station_circuit.jpeg)

<!-- Video: edit this file on github.com and drag the mp4 here (max 10 MB). -->

https://github.com/user-attachments/assets/c8738dbd-95ae-4017-94b1-b43b7b1da6b0



| Part | ESP32 pin |
|---|---|
| LED + 220 Ω resistor | GPIO 18 |
| Button | GPIO 4 |
| Potentiometer (wiper) | GPIO 15 (ADC2; will move to an ADC1 pin when Wi-Fi is added) |

### What broke and how I fixed it

The LED would not light up although the code had no errors. I measured step by step with a
multimeter: 3.38 V at the GPIO pin, 0 V at the end of the jumper wire, and the wire itself was
fine (0.6 Ω). The ESP32 was not fully seated in the breadboard, so the wire never touched the
pin's metal strip. Measure at the source first, then follow the path.

## 4. Matrix multiplication from scratch

`matmul.py` implements `C[i][j] = Σ A[i][k] · B[k][j]` with three nested loops and raises a
`ValueError` for incompatible shapes. `matmul_benchmark.py` checks it against NumPy on random
matrices:

```
   n |    python |      numpy | speedup | same
  50 |    0.0095 s |  0.000024 s |     395x | True
 100 |    0.0784 s |  0.000135 s |     580x | True
 200 |    0.7402 s |  0.001300 s |     569x | True
```

The results match NumPy, and NumPy is several hundred times faster. Doubling n makes pure Python
about 8–10 times slower, as expected from n³ growth.

## Setup

```bash
python -m venv .venv
.venv\Scripts\python.exe -m pip install numpy matplotlib esptool
```
