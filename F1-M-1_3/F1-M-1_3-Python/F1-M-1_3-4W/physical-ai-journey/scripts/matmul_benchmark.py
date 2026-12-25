import time

import numpy as np

from physical_ai.linalg import matmul

SIZES = [50, 100, 200]


def benchmark(n: int) -> None:
    a_np = np.random.rand(n, n)
    b_np = np.random.rand(n, n)
    a_list = a_np.tolist()
    b_list = b_np.tolist()

    start = time.perf_counter()
    result_python = matmul(a_list, b_list)
    python_time = time.perf_counter() - start

    a_np @ b_np  # warm-up

    start = time.perf_counter()
    result_numpy = a_np @ b_np
    numpy_time = time.perf_counter() - start

    same = np.allclose(result_python, result_numpy)
    speedup = python_time / numpy_time

    print(
        f"{n:>4} | {python_time:9.4f} s | {numpy_time:9.6f} s | "
        f"{speedup:7.0f}x | {same}"
    )


if __name__ == "__main__":
    print("   n |    python |      numpy | speedup | same")
    for n in SIZES:
        benchmark(n)
