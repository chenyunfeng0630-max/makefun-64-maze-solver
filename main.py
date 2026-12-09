#!/usr/bin/env python3
"""64-Maze Blitz: fastest exact shortest-path solver.

Reads a batch of mazes and writes one shortest-path length per maze.
Grading mode (the real one): read the single /input/<id>.in file and
write /output/<id>.out.  Fallback (local sample check): read stdin,
write stdout.

Algorithm: bidirectional breadth-first search on a flat grid padded
with walls, layer by layer.  Neighbours are checked unrolled, with
no per-cell tuple/dict/set work.  Distances are kept in two int
arrays (0 = unvisited, else distance+1) so a meeting of the two
frontiers gives the exact shortest length.
"""
import os
import sys
from array import array

WALL = 35  # ord('#')


def solve_one(tokens, pos, R, C):
    """Solve one maze. tokens[pos:pos+R] are its rows (bytes).
    Returns (answer, new_pos)."""
    W = C + 2
    N = (R + 2) * W
    grid = bytearray(b'#' * N)
    start = -1
    end = -1
    # Copy rows into the padded grid, locating S and E with C-speed find.
    for r in range(R):
        row = tokens[pos]
        pos += 1
        base = (r + 1) * W + 1
        grid[base:base + C] = row
        s = row.find(b'S')
        if s >= 0:
            start = base + s
        e = row.find(b'E')
        if e >= 0:
            end = base + e
    # Bidirectional BFS, layer by layer, expanding the smaller frontier.
    dist_s = array('i', bytes(4 * N))  # zero-filled int array
    dist_e = array('i', bytes(4 * N))
    dist_s[start] = 1
    dist_e[end] = 1
    front_s = [start]
    front_e = [end]
    ds = 1
    de = 1
    # Local bindings for the hot loop.
    g = grid
    while front_s and front_e:
        # Expand the smaller frontier.
        if len(front_s) <= len(front_e):
            nxt = []
            append = nxt.append
            ds += 1
            for cur in front_s:
                # Unrolled neighbours: up, down, left, right.
                nb = cur - W
                if g[nb] != WALL and not dist_s[nb]:
                    if dist_e[nb]:
                        return ds + dist_e[nb] - 2, pos
                    dist_s[nb] = ds
                    append(nb)
                nb = cur + W
                if g[nb] != WALL and not dist_s[nb]:
                    if dist_e[nb]:
                        return ds + dist_e[nb] - 2, pos
                    dist_s[nb] = ds
                    append(nb)
                nb = cur - 1
                if g[nb] != WALL and not dist_s[nb]:
                    if dist_e[nb]:
                        return ds + dist_e[nb] - 2, pos
                    dist_s[nb] = ds
                    append(nb)
                nb = cur + 1
                if g[nb] != WALL and not dist_s[nb]:
                    if dist_e[nb]:
                        return ds + dist_e[nb] - 2, pos
                    dist_s[nb] = ds
                    append(nb)
            front_s = nxt
        else:
            nxt = []
            append = nxt.append
            de += 1
            for cur in front_e:
                nb = cur - W
                if g[nb] != WALL and not dist_e[nb]:
                    if dist_s[nb]:
                        return dist_s[nb] + de - 2, pos
                    dist_e[nb] = de
                    append(nb)
                nb = cur + W
                if g[nb] != WALL and not dist_e[nb]:
                    if dist_s[nb]:
                        return dist_s[nb] + de - 2, pos
                    dist_e[nb] = de
                    append(nb)
                nb = cur - 1
                if g[nb] != WALL and not dist_e[nb]:
                    if dist_s[nb]:
                        return dist_s[nb] + de - 2, pos
                    dist_e[nb] = de
                    append(nb)
                nb = cur + 1
                if g[nb] != WALL and not dist_e[nb]:
                    if dist_s[nb]:
                        return dist_s[nb] + de - 2, pos
                    dist_e[nb] = de
                    append(nb)
            front_e = nxt
    return -1, pos


def solve_data(data):
    tokens = data.split()
    if not tokens:
        return b''
    t = int(tokens[0])
    pos = 1
    out = []
    append_out = out.append
    for _ in range(t):
        R = int(tokens[pos])
        C = int(tokens[pos + 1])
        pos += 2
        ans, pos = solve_one(tokens, pos, R, C)
        append_out(str(ans).encode())
    return b'\n'.join(out) + (b'\n' if out else b'')


def main():
    # Grading mode: exactly one .in file under /input.
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    in_files = [n for n in names if n.endswith('.in')]
    if len(in_files) == 1:
        in_path = os.path.join('/input', in_files[0])
        stem = in_files[0][:-3]
        with open(in_path, 'rb') as f:
            data = f.read()
        result = solve_data(data)
        os.makedirs('/output', exist_ok=True)
        with open(os.path.join('/output', stem + '.out'), 'wb') as f:
            f.write(result)
        return
    # Fallback: stdin -> stdout (local sample check).
    data = sys.stdin.buffer.read()
    sys.stdout.buffer.write(solve_data(data))


if __name__ == '__main__':
    main()
