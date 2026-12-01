from collections import defaultdict
import heapq
import math

def run():
    id_map = defaultdict(int)
    for line in open("input.txt"):
        id_map[int(line)]+=1
    top_three = heapq.nlargest(3, id_map.items(), key=lambda item: item[1])
    bottom_three = heapq.nsmallest(3, id_map.items(), key=lambda item: item[1])
    return math.prod(item[0] for item in top_three), math.prod(item[0] for item in bottom_three)

if __name__ == "__main__":
    part1,part2 = run()
    print("Part 1:",part1)
    print("Part 2:",part2)