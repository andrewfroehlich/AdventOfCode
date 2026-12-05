from collections import deque

def run_seq(i1, i2="", i3=""):
    code = run_instr(0, i1[1:-1])
    if i2 != "":
        code = run_instr(code, i2[1:-1])
        if i3 != "":
            code = run_instr(code, i3[1:-1])
    return code

def run_instr(code, inst):
    candidate = 0
    if inst == "bksp":
        candidate = 0 if code < 10 else int(str(code)[:-1])
    elif inst == "oct":
        candidate = int(f"{code:o}")
    elif inst[0] == "*":
        candidate = code * int(inst[1:])
    elif inst[0] == "/":
        candidate = code // int(inst[1:])
    elif len(inst) > 1 and inst[1] == "-":
        candidate = int(str(code).replace(inst[0], inst[3]))
    else:
        candidate = int(str(code) + inst)
    return code if len(str(candidate))>4 else candidate

def part1():
    instructions = open("input.txt").read().strip().split(" ")
    values = set()
    for i1 in range(len(instructions)):
        values.add(run_seq(instructions[i1]))
        for i2 in range(len(instructions)):
            values.add(run_seq(instructions[i1], instructions[i2]))
            for i3 in range(len(instructions)):
                values.add(run_seq(instructions[i1], instructions[i2], instructions[i3]))
    return sum(values)

def part2():
    to_search, values = deque([0]), {0}
    instructions = open("input.txt").read().strip().split(" ")
    while len(to_search) > 0:
        code = to_search.popleft()
        for inst in instructions:
            new_code = run_instr(code, inst[1:-1])
            if new_code not in values:
                values.add(new_code)
                to_search.append(new_code)
    return sum(values)

if __name__ == "__main__":
    print("Part 1:",part1())
    print("Part 2:",part2())