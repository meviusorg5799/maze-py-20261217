"""Fastest Python 3.13 maze shortest-path solver (make.fun bounty entry).

Bidirectional level-by-level BFS over a single merged distance list:
0 = open/unvisited, 1 = wall, A-side distance d stored as d+2,
B-side distance d stored as -(d+2). The smaller frontier expands each
level; a size-1 frontier chain-walks through corridors (skipping the
cell it came from) without level-list churn. The maze block's own
newline bytes become the right-edge walls and one prepended wall row
covers the top/left edges, so neighbor checks need no bounds tests.
A meeting found while expanding a level is optimal once that level
finishes: any still-undetected path is at least da+db long, and every
candidate found so far is at most da+db.
"""

import os
import sys

# '#' and '\n' -> 1 (wall); '.', 'S', 'E' -> 0 (open).
_TAB = bytes(1 if i in (35, 10) else 0 for i in range(256))


def solve(block):
    nl = block.find(b"\n")
    cols = len(block) if nl < 0 else nl
    stride = cols + 1
    d = list(b"\x01" * stride + block.translate(_TAB) + b"\x01" * (stride + 1))
    s = block.find(b"S") + stride
    e = block.find(b"E") + stride
    d[s] = 2
    d[e] = -2
    fa = [s]
    fb = [e]
    da = 0
    db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            if len(fa) == 1:
                x = fa[0]
                prev = -1
                steps = 0
                while steps < 512:
                    nd = da + 3
                    cb = da - 1
                    best = 0
                    nxt1 = -1
                    cnt = 0
                    y = x + 1
                    if y != prev:
                        v = d[y]
                        if v <= 0:
                            if v == 0:
                                cnt += 1
                                nxt1 = y
                            else:
                                c = cb - v
                                if not best or c < best:
                                    best = c
                    y = x - 1
                    if y != prev:
                        v = d[y]
                        if v <= 0:
                            if v == 0:
                                cnt += 1
                                nxt1 = y
                            else:
                                c = cb - v
                                if not best or c < best:
                                    best = c
                    y = x + stride
                    if y != prev:
                        v = d[y]
                        if v <= 0:
                            if v == 0:
                                cnt += 1
                                nxt1 = y
                            else:
                                c = cb - v
                                if not best or c < best:
                                    best = c
                    y = x - stride
                    if y != prev:
                        v = d[y]
                        if v <= 0:
                            if v == 0:
                                cnt += 1
                                nxt1 = y
                            else:
                                c = cb - v
                                if not best or c < best:
                                    best = c
                    if best:
                        return best
                    if cnt == 1:
                        d[nxt1] = nd
                        prev = x
                        x = nxt1
                        da += 1
                        steps += 1
                        continue
                    if cnt == 0:
                        fa = []
                    else:
                        nxt = []
                        for y in (x + 1, x - 1, x + stride, x - stride):
                            if d[y] == 0:
                                d[y] = nd
                                nxt.append(y)
                        fa = nxt
                        da += 1
                    break
                else:
                    fa = [x]
                continue
            nd = da + 3
            cb = da - 1
            best = 0
            nxt = []
            ap = nxt.append
            for x in fa:
                y = x + 1
                v = d[y]
                if v <= 0:
                    if v == 0:
                        d[y] = nd
                        ap(y)
                    else:
                        c = cb - v
                        if not best or c < best:
                            best = c
                y = x - 1
                v = d[y]
                if v <= 0:
                    if v == 0:
                        d[y] = nd
                        ap(y)
                    else:
                        c = cb - v
                        if not best or c < best:
                            best = c
                y = x + stride
                v = d[y]
                if v <= 0:
                    if v == 0:
                        d[y] = nd
                        ap(y)
                    else:
                        c = cb - v
                        if not best or c < best:
                            best = c
                y = x - stride
                v = d[y]
                if v <= 0:
                    if v == 0:
                        d[y] = nd
                        ap(y)
                    else:
                        c = cb - v
                        if not best or c < best:
                            best = c
            if best:
                return best
            fa = nxt
            da += 1
        else:
            if len(fb) == 1:
                x = fb[0]
                prev = -1
                steps = 0
                while steps < 512:
                    nd = -db - 3
                    cb = db - 1
                    best = 0
                    nxt1 = -1
                    cnt = 0
                    y = x + 1
                    if y != prev:
                        v = d[y]
                        if v == 0:
                            cnt += 1
                            nxt1 = y
                        elif v > 1:
                            c = cb + v
                            if not best or c < best:
                                best = c
                    y = x - 1
                    if y != prev:
                        v = d[y]
                        if v == 0:
                            cnt += 1
                            nxt1 = y
                        elif v > 1:
                            c = cb + v
                            if not best or c < best:
                                best = c
                    y = x + stride
                    if y != prev:
                        v = d[y]
                        if v == 0:
                            cnt += 1
                            nxt1 = y
                        elif v > 1:
                            c = cb + v
                            if not best or c < best:
                                best = c
                    y = x - stride
                    if y != prev:
                        v = d[y]
                        if v == 0:
                            cnt += 1
                            nxt1 = y
                        elif v > 1:
                            c = cb + v
                            if not best or c < best:
                                best = c
                    if best:
                        return best
                    if cnt == 1:
                        d[nxt1] = nd
                        prev = x
                        x = nxt1
                        db += 1
                        steps += 1
                        continue
                    if cnt == 0:
                        fb = []
                    else:
                        nxt = []
                        for y in (x + 1, x - 1, x + stride, x - stride):
                            if d[y] == 0:
                                d[y] = nd
                                nxt.append(y)
                        fb = nxt
                        db += 1
                    break
                else:
                    fb = [x]
                continue
            nd = -db - 3
            cb = db - 1
            best = 0
            nxt = []
            ap = nxt.append
            for x in fb:
                y = x + 1
                v = d[y]
                if v == 0:
                    d[y] = nd
                    ap(y)
                elif v > 1:
                    c = cb + v
                    if not best or c < best:
                        best = c
                y = x - 1
                v = d[y]
                if v == 0:
                    d[y] = nd
                    ap(y)
                elif v > 1:
                    c = cb + v
                    if not best or c < best:
                        best = c
                y = x + stride
                v = d[y]
                if v == 0:
                    d[y] = nd
                    ap(y)
                elif v > 1:
                    c = cb + v
                    if not best or c < best:
                        best = c
                y = x - stride
                v = d[y]
                if v == 0:
                    d[y] = nd
                    ap(y)
                elif v > 1:
                    c = cb + v
                    if not best or c < best:
                        best = c
            if best:
                return best
            fb = nxt
            db += 1
    return -1


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        inp = "/input/" + name
        out = "/output/" + (name[:-3] + ".out" if name.endswith(".in") else name + ".out")
        try:
            os.makedirs("/output", exist_ok=True)
        except OSError:
            pass
    else:
        inp, out = sys.argv[1], sys.argv[2]
    with open(inp, "rb") as f:
        data = f.read()
    if b"\r" in data:
        data = data.replace(b"\r", b"")
    ans = [str(solve(b)) for b in data.rstrip(b"\n").split(b"\n\n") if b]
    with open(out, "w") as f:
        f.write("\n".join(ans) + "\n")


if __name__ == "__main__":
    main()
