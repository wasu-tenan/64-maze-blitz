"""64-Maze Blitz: fastest exact shortest-path solver for batches of grid mazes.

Reads a batch of mazes from /input/<id>.in (the only file in /input) and writes
one line per maze to /output/<id>.out: the minimum number of 4-directional
steps from 'S' to 'E', or -1 when 'E' cannot be reached. With no /input file
present it reads standard input and writes standard output instead, so the
public sample check works too.

Method: bidirectional breadth-first search over one flat grid padded with a
wall border, so neighbours are always in-bounds and no edge test is needed.
Both frontiers expand level by level, always the smaller one first; the search
stops as soon as the two depths prove no shorter path can still be found.
A maze with no interior wall is answered by its Manhattan distance, which a
single C-speed byte count detects. Standard library only, Python 3.13.
"""

import os
import sys

WALL = 35  # ord('#')
START = 83  # ord('S')
EXIT = 69  # ord('E')
INF = 1 << 30


def solve_maze(rows, nrows, ncols):
    """Shortest S-to-E step count for one maze, or -1 when unreachable."""
    width = ncols + 2
    size = (nrows + 2) * width
    grid = bytearray(b"#" * size)
    for i, row in enumerate(rows):
        base = (i + 1) * width + 1
        grid[base:base + ncols] = row
    start = grid.index(START)
    exit_ = grid.index(EXIT)

    # No interior wall: the open grid's shortest path is the Manhattan distance.
    if grid.count(WALL) == size - nrows * ncols:
        sr, sc = divmod(start, width)
        er, ec = divmod(exit_, width)
        return abs(sr - er) + abs(sc - ec)

    dist_s = [-1] * size
    dist_e = [-1] * size
    dist_s[start] = 0
    dist_e[exit_] = 0
    queue_s = [start]
    queue_e = [exit_]
    head_s = 0
    head_e = 0
    depth_s = 0
    depth_e = 0
    best = INF
    # Neighbours are unrolled: the padded border is always a wall, so no
    # bounds test is needed and each step is one byte test plus one list test.
    while head_s < len(queue_s) and head_e < len(queue_e):
        if len(queue_s) - head_s <= len(queue_e) - head_e:
            # One level outwards from the start.
            end = len(queue_s)
            nxt = depth_s + 1
            while head_s < end:
                cell = queue_s[head_s]
                head_s += 1
                nb = cell - 1
                if grid[nb] != WALL and dist_s[nb] < 0:
                    dist_s[nb] = nxt
                    queue_s.append(nb)
                    if dist_e[nb] >= 0 and nxt + dist_e[nb] < best:
                        best = nxt + dist_e[nb]
                nb = cell + 1
                if grid[nb] != WALL and dist_s[nb] < 0:
                    dist_s[nb] = nxt
                    queue_s.append(nb)
                    if dist_e[nb] >= 0 and nxt + dist_e[nb] < best:
                        best = nxt + dist_e[nb]
                nb = cell - width
                if grid[nb] != WALL and dist_s[nb] < 0:
                    dist_s[nb] = nxt
                    queue_s.append(nb)
                    if dist_e[nb] >= 0 and nxt + dist_e[nb] < best:
                        best = nxt + dist_e[nb]
                nb = cell + width
                if grid[nb] != WALL and dist_s[nb] < 0:
                    dist_s[nb] = nxt
                    queue_s.append(nb)
                    if dist_e[nb] >= 0 and nxt + dist_e[nb] < best:
                        best = nxt + dist_e[nb]
            depth_s = nxt
        else:
            # One level outwards from the exit.
            end = len(queue_e)
            nxt = depth_e + 1
            while head_e < end:
                cell = queue_e[head_e]
                head_e += 1
                nb = cell - 1
                if grid[nb] != WALL and dist_e[nb] < 0:
                    dist_e[nb] = nxt
                    queue_e.append(nb)
                    if dist_s[nb] >= 0 and nxt + dist_s[nb] < best:
                        best = nxt + dist_s[nb]
                nb = cell + 1
                if grid[nb] != WALL and dist_e[nb] < 0:
                    dist_e[nb] = nxt
                    queue_e.append(nb)
                    if dist_s[nb] >= 0 and nxt + dist_s[nb] < best:
                        best = nxt + dist_s[nb]
                nb = cell - width
                if grid[nb] != WALL and dist_e[nb] < 0:
                    dist_e[nb] = nxt
                    queue_e.append(nb)
                    if dist_s[nb] >= 0 and nxt + dist_s[nb] < best:
                        best = nxt + dist_s[nb]
                nb = cell + width
                if grid[nb] != WALL and dist_e[nb] < 0:
                    dist_e[nb] = nxt
                    queue_e.append(nb)
                    if dist_s[nb] >= 0 and nxt + dist_s[nb] < best:
                        best = nxt + dist_s[nb]
            depth_e = nxt
        # Any meeting still undiscovered needs at least one more level from
        # each side, so it cannot beat the best path already found.
        if depth_s + depth_e + 2 >= best:
            break

    return -1 if best == INF else best


def solve_all(data):
    """Solve every maze in one input batch; return the answer text."""
    lines = data.split(b"\n")
    total = int(lines[0])
    pos = 1
    answers = []
    for _ in range(total):
        r_text, c_text = lines[pos].split()
        nrows = int(r_text)
        ncols = int(c_text)
        pos += 1
        answers.append(str(solve_maze(lines[pos:pos + nrows], nrows, ncols)))
        pos += nrows
    return ("\n".join(answers) + "\n").encode()


def main():
    in_path = None
    out_path = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_path = os.path.join("/input", name)
            out_path = os.path.join("/output", name[:-3] + ".out")
            break
    if in_path is None:
        sys.stdout.buffer.write(solve_all(sys.stdin.buffer.read()))
        return
    with open(in_path, "rb") as handle:
        data = handle.read()
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "wb") as handle:
        handle.write(solve_all(data))


if __name__ == "__main__":
    main()
