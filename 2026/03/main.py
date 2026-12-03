def metadata():
    trees = set()
    max_x,max_y = 0,0
    for y, line in enumerate(open("input.txt")):
        for x, c in enumerate(line.strip()):
            if c == "#":
                trees.add((x, y))
                max_x,max_y = max(max_x, x), max(max_y, y)
    return trees, max_x, max_y

def part1(trees, max_x, max_y):
    boxes = 0
    for x,y in trees:
        for size in range(1, min(max_x-x, max_y-y)+1):
            if (x+size,y) in trees and (x,y+size) in trees and (x+size,y+size) in trees:
                boxes += 1
    return boxes

def part2(trees, max_x, max_y):
    boxes = 0
    for x,y in trees:
        for size in range(1, max(max_x-x, max_y-y)+1):
            for rotation in range(0,size):
                if (x+size-rotation,y+rotation) in trees and (x+size-2*rotation,y+size) in trees and (x-rotation,y+size-rotation) in trees:
                    boxes += 1
    return boxes

if __name__ == "__main__":
    trees, max_x, max_y = metadata()
    print("Part 1:",part1(trees, max_x, max_y))
    print("Part 2:",part2(trees, max_x, max_y))