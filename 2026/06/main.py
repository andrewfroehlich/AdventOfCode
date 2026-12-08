from collections import defaultdict

def build_grid():
    edges = defaultdict(set)
    for line in open("input.txt"):
        a, bs = line.split("-")
        for b in bs.split(","):
            edges[int(a)].add(int(b))
            edges[int(b)].add(int(a))
    n = int(len(edges) ** 0.5) - 1
    grid, used = {}, {}
    for y in range(n + 1):
        for x in range(n + 1):
            adjacents = 4 - (1 if x in (0,n) else 0) - (1 if y in (0,n) else 0)
            pool = set(edges)
            if (x - 1, y) in grid:
                pool &= edges[grid[x - 1, y]]
            if (x, y - 1) in grid:
                pool &= edges[grid[x, y - 1]]
            for candidate in pool:
                if candidate not in used and len(edges[candidate]) == adjacents:
                    grid[x, y] = candidate
                    used[candidate] = (x, y)
                    break
    return grid, used, n

def part1(grid, n):
    return grid[n // 2, n // 2]

def part2(grid, used, n):
    return "nope"

if __name__ == "__main__":
    grid, used, n = build_grid()
    print("Part 1:",part1(grid, n))
    print("Part 2:",part2(grid, used, n))