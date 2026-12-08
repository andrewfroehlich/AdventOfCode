from collections import deque

def find(target):
    to_process,coords = deque(),dict()
    for line in open("input.txt"):
        to_process.append(line)
    while len(to_process) > 0:
        print(len(to_process),len(coords))
        line = to_process.popleft().strip()
        if " at " in line:
            name,coord = line.split(" is at ")
            x,y = map(int,coord.split(","))
            coords[name.strip()] = (x,y)
        elif " from " in line:
            parts = line.split(" ")
            if parts[-1] not in coords:
                to_process.append(line)
            else:
                del_x,del_y = parts[2].split(",")
                x = coords[parts[-1]][0] + (int(del_x[1:]) if del_x[0] == "+" else -int(del_x[1:]))
                y = coords[parts[-1]][1] + (int(del_y[1:]) if del_y[0] == "+" else -int(del_y[1:]))
                coords[parts[0]] = (x,y)
        else: #between
            parts = line.split(" ")
            if parts[-1] not in coords or parts[-3] not in coords:
                to_process.append(line)
            else:
                x1,y1 = coords[parts[-3]]
                x2,y2 = coords[parts[-1]]
                x,y = (x1+x2)//2,(y1+y2)//2
                coords[parts[0]] = (x,y)
        if target in coords:
            return coords[target]
    return 0

def part1():
    return find("SHOVEL")

def part2():
    return find("X")

if __name__ == "__main__":
    print("Part 1:",part1())
    print("Part 2:",part2())