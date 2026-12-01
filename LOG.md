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
