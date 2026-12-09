def place_piece(grid, x, y):
    directions = {(-1,0):"L", (1,0):"R", (0,-1):"U", (0,1):"D"}
    valid_connections = {(-1,0):{"-","L","F","."}, (1,0):{"-","7","J","."}, (0,-1):{"|","7","F","."}, (0,1):{"|","L","J","."}}
    found,broken = [],[]
    for i,j in directions:
        if 0<=(x+i)<len(grid[y]) and 0<=(y+j)<len(grid) and grid[y+j][x+i] in valid_connections[(i,j)]:
            found.append(directions[(i,j)])
            if grid[y+j][x+i] == ".":
                broken.append(directions[(i,j)])
    if len(found) == 2:
        return {"LR":"-","LU":"J","LD":"7","RU":"L","RD":"F","UD":"|"}["".join(found)]
    elif len(found) - len(broken) == 2:
        found = [item for item in found if item not in broken]
        return {"LR":"-","LU":"J","LD":"7","RU":"L","RD":"F","UD":"|"}["".join(found)]
    return ""

def part1():
    grid = list()
    for line in open("input.txt"):
        grid.append(list(line.strip()))
    changed = 1
    while changed > 0:
        changed = 0
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if grid[y][x] == ".":
                    new_piece = place_piece(grid, x, y)
                    if new_piece:
                        grid[y][x] = new_piece
                        changed += 1
    piece_score, total_score = {"|":2, "-":3, "F":5, "7":7, "L":11, "J":13}, 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] in piece_score:
                total_score += piece_score[grid[y][x]] * (1 + y + (1000*x))
    return total_score

def part2():
    return "nope"

if __name__ == "__main__":
    print("Part 1:",part1())
    print("Part 2:",part2())