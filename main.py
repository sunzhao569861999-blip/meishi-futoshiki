import os
import sys


def solve_one(n, grid, less):
    """grid: list of lists (0 = empty). less: list of (r1,c1,r2,c2)
    meaning grid[r1][c1] < grid[r2][c2]. Returns solved grid."""
    row_mask = [0] * n
    col_mask = [0] * n
    empties = []
    for r in range(n):
        for c in range(n):
            v = grid[r][c]
            if v:
                bit = 1 << v
                row_mask[r] |= bit
                col_mask[c] |= bit
            else:
                empties.append((r, c))
    # inequality neighbours: for each cell, cells that must be smaller /
    # larger than it
    smaller = {}
    larger = {}
    for r1, c1, r2, c2 in less:
        larger.setdefault((r1, c1), []).append((r2, c2))
        smaller.setdefault((r2, c2), []).append((r1, c1))
    full = (1 << (n + 1)) - 2  # bits 1..n

    def candidates(r, c):
        mask = full & ~row_mask[r] & ~col_mask[c]
        lo, hi = 1, n
        for r2, c2 in smaller.get((r, c), ()):
            v = grid[r2][c2]
            if v and v + 1 > lo:
                lo = v + 1
        for r2, c2 in larger.get((r, c), ()):
            v = grid[r2][c2]
            if v and v - 1 < hi:
                hi = v - 1
        if lo > 1:
            mask &= ~((1 << lo) - 1)
        if hi < n:
            mask &= (1 << (hi + 1)) - 1
        return mask

    def search():
        # pick the empty cell with fewest candidates (MRV)
        best = None
        best_mask = 0
        best_count = n + 1
        for r, c in empties:
            if grid[r][c]:
                continue
            mask = candidates(r, c)
            count = bin(mask).count("1")
            if count == 0:
                return False
            if count < best_count:
                best_count = count
                best = (r, c)
                best_mask = mask
                if count == 1:
                    break
        if best is None:
            return True
        r, c = best
        mask = best_mask
        while mask:
            bit = mask & -mask
            mask ^= bit
            v = bit.bit_length() - 1
            grid[r][c] = v
            row_mask[r] |= bit
            col_mask[c] |= bit
            if search():
                return True
            grid[r][c] = 0
            row_mask[r] &= ~bit
            col_mask[c] &= ~bit
        return False

    search()
    return grid


def solve_text(text):
    nums = iter(text.split())
    try:
        t = int(next(nums))
    except StopIteration:
        return ""
    out_lines = []
    for _ in range(t):
        n = int(next(nums))
        k = int(next(nums))
        grid = [[int(next(nums)) for _ in range(n)] for _ in range(n)]
        less = []
        for _ in range(k):
            less.append((int(next(nums)), int(next(nums)),
                         int(next(nums)), int(next(nums))))
        solved = solve_one(n, grid, less)
        for row in solved:
            out_lines.append(" ".join(str(v) for v in row))
    return "\n".join(out_lines) + ("\n" if out_lines else "")


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    done = False
    if os.path.isdir(in_dir):
        for name in sorted(os.listdir(in_dir)):
            if name.endswith(".in"):
                with open(os.path.join(in_dir, name), encoding="utf-8") as f:
                    result = solve_text(f.read())
                os.makedirs(out_dir, exist_ok=True)
                with open(os.path.join(out_dir, name[:-3] + ".out"),
                          "w", encoding="utf-8") as f:
                    f.write(result)
                done = True
    if not done:
        sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
