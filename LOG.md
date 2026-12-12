# Learning Log

Weekly notes on my Physical AI roadmap. Short, honest, in English.

---

## Week 2 (Nov 23 – Dec 1, 2026): Pythonic code and first electronics

### What I did
- **Python:** comprehensions, generators (`yield`), decorators, context managers (`with`), `*args` / `**kwargs`.
- **Math:** matrices as linear transformations, matrix multiplication as composition, determinant,
  inverse matrices, solving `Ax = b`, rank, column space and null space. Practiced with NumPy.
- **Electronics:** voltage, current, resistance, Ohm's law, series and parallel circuits,
  voltage divider, LED resistor calculation.
- **Project:** button + LED toggle on ESP32 in Wokwi (pull-up input, edge detection, debounce).
  A small data pipeline: simulated temperature readings → CSV → Matplotlib plots
  (time series with moving average, histogram).
- **Git:** README with images, commit message rules, `.gitignore`.

### What was hard
- Pull-up logic is inverted: not pressed = 1, pressed = 0. I mixed this up at first.
- Small naming mistakes: wrong variable, wrong CSV column name (`KeyError`), using a global constant
  instead of the function parameter.
- Relative file paths depend on the working directory. Fixed with `Path(__file__)`.
- Floating-point numbers are not exact, so I compare them with `np.allclose`, not `==`.

### What I learned
- Read the error message first: most of my bugs were named in it.
- A matrix with `det = 0` squashes space, so it cannot be undone. No inverse.
- Use `np.linalg.solve` to solve a system, not `inv(A) @ b`.

### Next week
- Classes and OOP, dataclasses, error handling.
- Flash MicroPython to a real ESP32 and blink an LED (if the kit arrives).
- Write matrix multiplication in pure Python.

## Week 3 (Dec 1 – Dec 12, 2026): Clean Python and first ESP32 hardware

### What I did
- **Python:** classes, inheritance and composition, modules and packages, type hints, dataclasses,
  error handling with custom exceptions.
- **Math:** functions and graph transformations, exponential growth and decay, logarithms, ln, decibels.
  Matrix multiplication in pure Python, checked against NumPy.
- **Hardware:** installed the CP2102 driver, flashed MicroPython with esptool, used Thonny and the REPL.
  Real circuits: LED with PWM, button with pull-up and debounce, potentiometer with the ADC.
- **Project:** a `robot` package with sensors, motors and safe error handling. `io_station.py` on the ESP32:
  a button toggles an LED, a potentiometer sets its brightness, and values are sent as CSV over serial.
- **Tools:** rebuilt a broken virtual environment on Windows, used a multimeter for voltage and resistance.

### What was hard
- The LED did not light up. The ESP32 was not fully seated in the breadboard. I found it by measuring
  step by step with a multimeter.
- Updating state at the right time: the previous button value, the debounce timestamp, and the EMA
  (I used the new reading instead of the old filtered value twice).
- Naming mistakes: `row_value` vs `raw_value`, a function name used instead of an array.
- Composition was not clear at first. A simple Lamp/Room example helped.

### What I learned
- Measure at the source first, then follow the signal path.
- Before running a loop, trace two iterations in my head: what does each variable hold after each line?
- NumPy is hundreds of times faster than pure Python loops; matrix multiplication grows with n³.

### Next week
- pytest, pyproject.toml and a clean project structure.
- Electricity of digital I/O: pull-down, 3.3 V vs 5 V logic levels, level shifters.
- First real sensor (DHT22/BME280) and an ESP32 → computer serial data stream.