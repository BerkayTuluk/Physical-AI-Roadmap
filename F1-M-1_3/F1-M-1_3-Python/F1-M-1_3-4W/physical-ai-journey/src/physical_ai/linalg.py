Matris = list[list[float]]


def shape(m: Matris) -> tuple[int, int]:
    """Return the shape of a matrix as a tuple (rows, columns)."""
    if not m:
        return (0, 0)
    return (len(m), len(m[0]))


def matmul(A: Matris, B: Matris) -> Matris:
    rows_A, cols_A = shape(A)
    rows_B, cols_B = shape(B)

    if cols_A != rows_B:
        raise ValueError(
            f"{rows_A}x{cols_A} and {rows_B}x{cols_B} matrices cannot be multiplied."
        )

    result = [[0.0 for _ in range(cols_B)] for _ in range(rows_A)]

    for i in range(rows_A):
        for j in range(cols_B):
            for k in range(cols_A):
                result[i][j] += A[i][k] * B[k][j]

    return result


def print_matrix(M: Matris, text: str) -> Matris:
    print(text)
    for row in M:
        print(row)
    return M


if __name__ == "__main__":
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    result = matmul(A, B)
    print_matrix(result, "Test 1: 2x2 x 2x2:")

    C = [[1, 2, 3], [4, 5, 6]]
    D = [[7, 8], [9, 10], [11, 12]]
    result2 = matmul(C, D)
    print_matrix(result2, "Test 2: 2x3 x 3x2:")

    E = [[0, -1], [1, 0]]
    F = [[1], [0]]
    result3 = matmul(E, F)
    print_matrix(result3, "Test 3: 90 degree rotation x vector:")

    G = [[1, 2, 3], [4, 5, 6]]
    H = [[7, 8, 9], [1, 2, 3]]
    print("Test 4: 2x3 x 2x3 (should fail)")
    try:
        T = matmul(G, H)
    except ValueError as e:
        print(f"Error: {e}")
