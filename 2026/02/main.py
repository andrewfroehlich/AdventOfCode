from collections import Counter

def part1():
    inst_map = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}
    curr_i,total = 0,0
    for next in open("input.txt").read().strip():
        next_i = inst_map[next]
        total += 6 if (next_i == curr_i) else (next_i - curr_i + 6) % 6
        curr_i = next_i
    return total

def part2():
    # assumes every letter appears at least once
    return len(open("input.txt").read().strip())*6 - 5

if __name__ == "__main__":
    print("Part 1:",part1())
    print("Part 2:",part2())