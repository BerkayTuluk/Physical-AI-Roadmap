# physical-ai-journey

My learning repository for the Physical AI roadmap. I am working through it as a
series of projects: each phase ends with something that runs on real (or simulated)
hardware.

**Current phase:** F1 – Project 1, Sensor station (Python, tools and first hardware)

## Repository structure

```
physical-ai-journey/
├── src/            # Python code that runs on the computer
├── firmware/       # MicroPython code that runs on the ESP32
├── data/           # generated data (not committed, see .gitignore)
├── plots/          # generated plots
├── docs/
│   ├── images/     # circuit screenshots and photos
│   └── electronics.md
├── LOG.md          # weekly learning log
└── README.md
```

## How to run

Create a virtual environment and install the dependencies:

```
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install matplotlib
```

Run the scripts from the repository root:

```
python src/simulate_log.py       # appends 100 simulated readings to data/temperature_log.csv
python src/plot_log.py           # reads the log and saves the plots to plots/
```

Both scripts build their paths from the script location
(`Path(__file__).resolve().parent.parent`), so they also work when started from
another folder.

## Week 1 – Python basics and first LED

- Set up Python, a virtual environment, VS Code and Jupyter.
- Practised core data structures (list, tuple, dict, set), functions and modules.
- `sensor_stats.py`: generates random temperature values and computes min, max and
  average with my own functions, checked against the built-in ones with `assert`.
- First ESP32 circuit in the Wokwi simulator: an LED on GPIO 2 with a 220 Ω resistor,
  blinking every 0.5 s.

## Week 2 – First circuit and first data pipeline

### Button + LED (Wokwi)

Pressing the button toggles the LED. The button is connected between GPIO 4 and GND
and uses the ESP32's internal pull-up resistor, so the pin reads 1 when released and
0 when pressed (active low). The code detects the 1 → 0 transition, so holding the
button down only toggles the LED once. A 50 ms delay after each press handles
contact bounce.

![Button and LED circuit](docs/images/button_led_wokwi.png)

- Code: [`firmware/button_toggle.py`](firmware/button_toggle.py)
- Simulation: [Open in Wokwi](https://wokwi.com/projects/482026221300209665)

### LED resistor

The LED needs a series resistor because it cannot limit its own current. For a red
LED (forward voltage about 2.0 V) on a 3.3 V ESP32 pin:

```
R = (3.3 V − 2.0 V) / 0.010 A = 130 Ω  →  next standard value: 150 Ω (≈ 8.7 mA)
```

The circuit uses 220 Ω, which gives about 5.9 mA: a little dimmer, still clearly
visible, and well below the ESP32's per-pin limit. More notes in
[`docs/electronics.md`](docs/electronics.md).

### Simulated temperature log

`src/simulate_log.py` generates 100 temperature readings, one second apart, starting
at 22.0 °C. Each new value is the previous one plus a slow drift (the room
temperature changing) and Gaussian noise (the sensor's measurement error). The
readings get ISO 8601 timestamps and are appended to `data/temperature_log.csv`. The
header row is written only when the file is new.

`src/plot_log.py` reads the log back and draws two plots:

- **Time series:** raw readings and a 10-point moving average. The average smooths
  out the noise but still follows the slow drift.
- **Histogram:** how the readings are distributed. Most values sit near the average,
  and extreme values are rare.

![Temperature time series](plots/temperature_timeseries.png)

![Temperature histogram](plots/temperature_histogram.png)

## What I learned this week

- Decorators and context managers: a `@timer` decorator and a `timed` context manager
  that measure how long code takes.
- The difference between printing a value and returning it.
- Ohm's law, series and parallel circuits, voltage dividers and how to size an LED
  resistor.
- Why relative paths depend on the working directory, and how to avoid it.
