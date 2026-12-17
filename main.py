import os
import sys
from os import listdir, environ
from os.path import join

# Futoshiki solver: bitmask domains, queue-driven propagation of
# row/column singletons and inequality bounds, hidden-single scans,
# then branching on the cell with the fewest remaining values.

POP = [bin(i).count("1") for i in range(256)]
LOWBIT_VALUE = [0] * 256
for _v in range(1, 9):
    LOWBIT_VALUE[1 << (_v - 1)] = _v


def solve_puzzle(n, givens, edges):
    cells = n * n
    full = (1 << n) - 1
    # below[k]: values < k ; above[k]: values > k  (k is a value 1..n)
    below = [0] * (n + 2)
    above = [0] * (n + 2)
    for k in range(1, n + 1):
        below[k] = (1 << (k - 1)) - 1
        above[k] = full ^ ((1 << k) - 1)

    peers = []
    for r in range(n):
        for c in range(n):
            p = [r * n + cc for cc in range(n) if cc != c]
            p += [rr * n + c for rr in range(n) if rr != r]
            peers.append(p)
    units = []
    for r in range(n):
        units.append([r * n + c for c in range(n)])
    for c in range(n):
        units.append([r * n + c for r in range(n)])

    less_than = [[] for _ in range(cells)]    # less_than[a]: cells b with a < b
    greater_than = [[] for _ in range(cells)]  # greater_than[b]: cells a with a < b
    for a, b in edges:
        less_than[a].append(b)
        greater_than[b].append(a)

    masks0 = [full] * cells
    for i, g in enumerate(givens):
        if g:
            masks0[i] = 1 << (g - 1)

    def propagate(masks, stack):
        # stack holds cells whose domain just shrank (or all cells at start)
        while True:
            while stack:
                i = stack.pop()
                m = masks[i]
                if m == 0:
                    return False
                if m & (m - 1) == 0:
                    # singleton: remove its value from row and column peers
                    for j in peers[i]:
                        mj = masks[j]
                        if mj & m:
                            nj = mj & ~m
                            if nj == 0:
                                return False
                            masks[j] = nj
                            stack.append(j)
                lo = LOWBIT_VALUE[m & -m]
                hi = m.bit_length()
                # i < b  =>  b > lo(i)
                keep_above = above[lo]
                for b in less_than[i]:
                    mb = masks[b]
                    nb = mb & keep_above
                    if nb != mb:
                        if nb == 0:
                            return False
                        masks[b] = nb
                        stack.append(b)
                # a < i  =>  a < hi(i)
                keep_below = below[hi]
                for a in greater_than[i]:
                    ma = masks[a]
                    na = ma & keep_below
                    if na != ma:
                        if na == 0:
                            return False
                        masks[a] = na
                        stack.append(a)
            # hidden singles: a value that fits in only one cell of a unit
            changed = False
            for unit in units:
                once = 0
                twice = 0
                for i in unit:
                    m = masks[i]
                    twice |= once & m
                    once |= m
                singles = once & ~twice
                if singles:
                    for i in unit:
                        m = masks[i]
                        hit = m & singles
                        if hit and hit != m:
                            if hit & (hit - 1):
                                return False
                            masks[i] = hit
                            stack.append(i)
                            changed = True
            if not changed:
                return True

    def search(masks):
        # pick the undecided cell with the fewest values
        best = -1
        best_pop = 9
        for i in range(cells):
            m = masks[i]
            if m & (m - 1):
                p = POP[m]
                if p < best_pop:
                    best_pop = p
                    best = i
                    if p == 2:
                        break
        if best < 0:
            return masks
        m = masks[best]
        while m:
            bit = m & -m
            m ^= bit
            trial = masks[:]
            trial[best] = bit
            if propagate(trial, [best]):
                got = search(trial)
                if got is not None:
                    return got
        return None

    masks = masks0
    if not propagate(masks, list(range(cells))):
        return None
    solved = search(masks)
    if solved is None:
        return None
    return [LOWBIT_VALUE[m] for m in solved]


def run(data):
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]
    pos += 1
    out_lines = []
    for _ in range(t):
        n = nums[pos]
        k = nums[pos + 1]
        pos += 2
        givens = nums[pos:pos + n * n]
        pos += n * n
        edges = []
        for _ in range(k):
            r1, c1, r2, c2 = nums[pos:pos + 4]
            pos += 4
            edges.append((r1 * n + c1, r2 * n + c2))
        grid = solve_puzzle(n, givens, edges)
        for r in range(n):
            out_lines.append(" ".join(map(str, grid[r * n:(r + 1) * n])))
    return "\n".join(out_lines) + "\n"


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [x for x in listdir(in_dir) if x.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(join(in_dir, name), "rb") as f:
            data = f.read()
        result = run(data)
        os.makedirs(out_dir, exist_ok=True)
        with open(join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write(result)
    else:
        data = sys.stdin.buffer.read()
        if data.strip():
            sys.stdout.write(run(data))


if __name__ == "__main__":
    main()
