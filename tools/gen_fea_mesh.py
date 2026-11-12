"""Genera fea-mesh.svg: malla triangular desestructurada, tileable (periodica).

Uso:  python tools/gen_fea_mesh.py
Salida: fea-mesh.svg en la raiz del proyecto (baldosa 360x360 px).

Los vertices de una cuadricula N x N se desplazan con jitter pseudoaleatorio
determinista. El jitter se calcula sobre (i mod N, j mod N), de modo que los
bordes de la baldosa coinciden y el patron se repite sin costuras.
"""
import os
import random

TILE = 360          # px
N = 6               # celdas por lado (60 px)
JITTER = 0.34       # fraccion de celda
SEED = 7
LINE_OPACITY = 0.05   # 5 % sobre fondo oscuro
NODE_OPACITY = 0.08

rnd = random.Random(SEED)
cell = TILE / N

# Desplazamientos periodicos por vertice
off = {}
for i in range(N):
    for j in range(N):
        off[(i, j)] = (
            (rnd.random() - 0.5) * 2 * JITTER * cell,
            (rnd.random() - 0.5) * 2 * JITTER * cell,
        )

# Diagonal por celda
diag = {(i, j): rnd.random() < 0.5 for i in range(N) for j in range(N)}


def vert(i, j):
    ox, oy = off[(i % N, j % N)]
    return (i * cell + ox, j * cell + oy)


edges = set()


def add(a, b):
    edges.add((a, b) if a <= b else (b, a))


# Se generan celdas extra (-1..N) para que las aristas que cruzan el borde
# de la baldosa se dibujen completas en ambos lados.
for i in range(-1, N + 1):
    for j in range(-1, N + 1):
        p00, p10 = vert(i, j), vert(i + 1, j)
        p01, p11 = vert(i, j + 1), vert(i + 1, j + 1)
        add(p00, p10)
        add(p00, p01)
        add(p10, p11)
        add(p01, p11)
        if diag[(i % N, j % N)]:
            add(p00, p11)
        else:
            add(p10, p01)

path = "".join(
    "M{:.1f} {:.1f}L{:.1f} {:.1f}".format(a[0], a[1], b[0], b[1])
    for a, b in sorted(edges)
)

# Nodos (solo los de la baldosa unica)
nodes = "".join(
    '<circle cx="{:.1f}" cy="{:.1f}" r="1.3"/>'.format(*vert(i, j))
    for i in range(N)
    for j in range(N)
)

svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="{t}" height="{t}" '
    'viewBox="0 0 {t} {t}">'
    '<path d="{p}" fill="none" stroke="#93c5fd" stroke-opacity="{lo}" '
    'stroke-width="1" stroke-linecap="round"/>'
    '<g fill="#bfdbfe" fill-opacity="{no}">{n}</g></svg>'
).format(t=TILE, p=path, lo=LINE_OPACITY, no=NODE_OPACITY, n=nodes)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fea-mesh.svg")
with open(out, "w", encoding="utf-8") as f:
    f.write(svg)
print("OK:", os.path.normpath(out), len(svg), "bytes,", len(edges), "aristas")
