import pytest
import numpy as np
from physical_ai.linalg import matmul, shape

@pytest.mark.parametrize(
    "A, B, expected",
    [
        (
            [[1, 2], [3, 4]], [[5, 6], [7, 8]], [[19, 22], [43, 50]]
        ),
        (
            [[1, 2, 3], [4, 5, 6]], [[7, 8], [9, 10], [11, 12]], [[58, 64], [139, 154]]
        ),
        (
            [[0, -1], [1, 0]], [[1], [0]], [[0], [1]]
        )
    ],
    ids=[
        "2x2 x 2x2",
        "2x3 x 3x2",
        "90 degree rotation x vector"
    ],
)


def test_matmul(A, B, expected):
    result = matmul(A, B)
    assert result == expected


def test_shape():
    matrix = [[1, 2, 3], [4, 5, 6]]
    assert shape(matrix) == (2, 3)


def test_shape_empty():
    empty_matrix = []
    assert shape(empty_matrix) == (0, 0)


def test_matmul_incompatible_dimensions():
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[1, 2], [3, 4]]
    with pytest.raises(ValueError, match="cannot be multiplied"):
        matmul(A, B)


def test_matmul_against_numpy():
    rng = np.random.default_rng(seed=42)
    A = rng.random((5, 4))
    B = rng.random((4, 3))

    result = matmul(A.tolist(), B.tolist())
    expected = A @ B  # Using numpy's matmul operator for comparison
    assert np.allclose(result, expected), "The custom matmul function does not match numpy's result."