#Seed: abcde
#Password start: 60
#Password length: 8

def part1():
    lines = open("input.txt").read().splitlines()
    seed,n = list(lines[0].split(": ")[1].strip()),1
    start,length = int(lines[1].split(": ")[1].strip()), int(lines[2].split(": ")[1].strip())
    while len(seed) <= (start+length):
        for i in range(n-1+n-1,n-2,-1):
            seed.append(seed[i])
        #print("Step",n,"".join(seed))
        n+=1
    return "".join(seed[start-1:start-1+length])

def part2():
    return "nope"

if __name__ == "__main__":
    print("Part 1:",part1())
    print("Part 2:",part2())