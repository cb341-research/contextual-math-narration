#!/usr/bin/env python3
"""Check exact numerical examples and transcript structure. AI author: Codex (OpenAI)."""
from fractions import Fraction as F
from pathlib import Path


def multiply(left, right):
    return [[sum(x * y for x, y in zip(row, col))
             for col in zip(*right)] for row in left]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def difference(left, right):
    return [[x - y for x, y in zip(a, b)]
            for a, b in zip(left, right)]


A = [[1, 1], [0, 1], [1, 0]]
b = [[2], [1], [0]]
G = multiply(transpose(A), A)
G_inv = [[F(2, 3), F(-1, 3)], [F(-1, 3), F(2, 3)]]
assert G == [[2, 1], [1, 2]]
assert multiply(G, G_inv) == [[1, 0], [0, 1]]
assert multiply(transpose(A), b) == [[2], [3]]
x = multiply(G_inv, multiply(transpose(A), b))
assert x == [[F(1, 3)], [F(4, 3)]]
p = multiply(A, x)
assert p == [[F(5, 3)], [F(4, 3)], [F(1, 3)]]
r = difference(b, p)
assert r == [[F(1, 3)], [F(-1, 3)], [F(-1, 3)]]
assert multiply(transpose(A), r) == [[0], [0]]
P = multiply(multiply(A, G_inv), transpose(A))
assert P == transpose(P) == multiply(P, P)
assert multiply(P, b) == p
assert multiply(P, A) == A

S = [[1, 1], [0, 1]]
B = multiply(A, S)
assert B == [[1, 2], [0, 1], [1, 1]]
y = multiply([[1, -1], [0, 1]], x)
assert y == [[-1], [F(4, 3)]]
assert multiply(B, y) == p
BG_inv = [[F(2), F(-1)], [F(-1), F(2, 3)]]
assert multiply(multiply(transpose(B), B), BG_inv) == [[1, 0], [0, 1]]
assert multiply(multiply(B, BG_inv), transpose(B)) == P
assert multiply(multiply(A, [[2, 0], [0, 1]]), [[F(1, 6)], [F(4, 3)]]) == p

Q = [[1, 0, 0], [0, 1, 0], [1, -1, 0]]
assert multiply(Q, Q) == Q
assert transpose(Q) != Q
assert multiply(Q, A) == A
assert multiply(Q, [[0], [0], [1]]) == [[0], [0], [0]]
q = multiply(Q, b)
assert q == [[2], [1], [1]]
oblique_r = difference(b, q)
assert oblique_r == [[0], [0], [-1]]
assert multiply(transpose(r), r) == [[F(1, 3)]]
assert multiply(transpose(oblique_r), oblique_r) == [[1]]

folder = Path(__file__).resolve().parent
responses = (folder / "responses.txt").read_text().strip().split("\n\n")[1:]
expected = [f"T{target} C{condition}" for target in range(1, 5) for condition in range(3)]
expected.append("T3 C2 alternative")
assert [entry.splitlines()[0] for entry in responses] == expected
counts = [len(" ".join(entry.splitlines()[1:]).split()) for entry in responses]
assert max(counts) <= 100

sequence = ["S1", "S2", "T1", "S3", "T2", "S4", "T3", "S5", "S6", "T4", "S7"]
for name in ("formula-led.txt", "context-led.txt"):
    blocks = (folder / name).read_text().strip().split("\n\n")[1:]
    assert [block.split(". ", 1)[0] for block in blocks] == sequence
    print(f"{name}: {len(blocks)} source-aligned blocks, {sum(len(block.split()) - 1 for block in blocks)} words")
print(f"Validated exact linear algebra calculations and {len(responses)} context responses ({min(counts)}–{max(counts)} words).")
