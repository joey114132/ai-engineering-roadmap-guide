# 레슨 01/01: 순수 파이썬으로 만든 내적, 행렬-벡터 곱, 행렬 곱, 2x2 고유벡터
import math

A = [[1.5, 0.5], [0.5, 1.5]]  # the lesson's matrix: pull a pinned rubber sheet along one diagonal


def dot(u: list[float], v: list[float]) -> float:
    """Multiply matching entries and add them up."""
    if len(u) != len(v):
        raise ValueError(f"length {len(u)} does not match length {len(v)}")
    return sum(a * b for a, b in zip(u, v))


def matvec(A: list[list[float]], x: list[float]) -> list[float]:
    """Each output number is one row of A dotted with x. A has shape (rows, len(x))."""
    if any(len(row) != len(x) for row in A):
        raise ValueError(f"shape mismatch: a matrix with {len(A[0])} columns cannot act on a vector of length {len(x)}")
    return [dot(row, x) for row in A]


def matmul(A: list[list[float]], B: list[list[float]]) -> list[list[float]]:
    """The one matrix that does B first, then A. Column j of the result is A applied to column j of B."""
    cols = [matvec(A, [row[j] for row in B]) for j in range(len(B[0]))]
    return [[col[i] for col in cols] for i in range(len(A))]


def det2(A: list[list[float]]) -> float:
    return A[0][0] * A[1][1] - A[0][1] * A[1][0]


def unit(v: list[float]) -> list[float]:
    n = math.hypot(*v)
    return [c / n for c in v]


def eig2(A: list[list[float]]) -> list[tuple[float, list[float]]]:
    """Real eigenvalues of a 2x2 matrix with a unit eigenvector each, largest |lambda| first."""
    (a, b), (c, d) = A
    disc = (a + d) ** 2 / 4 - det2(A)
    if disc < 0:  # a rotation turns every arrow, so no arrow keeps its line
        raise ValueError("no real eigenvector: this matrix turns every arrow")
    lams = sorted(((a + d) / 2 + s * math.sqrt(disc) for s in (1, -1)), key=abs, reverse=True)
    out = []
    for lam in lams:  # solve (A - lam I) v = 0 from whichever row is not all zeros
        v = [b, lam - a] if b else [lam - d, c] if c else [1.0, 0.0] if lam == a else [0.0, 1.0]
        out.append((lam, unit(v)))
    return out  # shortcut: a repeated eigenvalue with a non-diagonal A returns the same vector twice


def blend(A: list[list[float]], t: float) -> list[list[float]]:
    """Slide from the identity (t=0, nothing moves) to A (t=1). Same eigenvectors as A at every t."""
    return [[(1 - t) * (i == j) + t * A[i][j] for j in range(2)] for i in range(2)]


if __name__ == "__main__":
    for lam, v in eig2(A):
        print(f"lambda={lam:.2f} v={[round(c, 3) for c in v]} A@v={[round(c, 3) for c in matvec(A, v)]}")
    print("A@(1,0) =", matvec(A, [1.0, 0.0]), " det =", det2(A))
