def check_sequence(code, seq_len):
    seq,seq_i = ["?"]*seq_len,0
    for i in range(len(code)):
        if code[i] != "?" and code[i] != seq[seq_i]:
            if seq[seq_i] == "?":
                seq[seq_i] = code[i]
            else:
                return False
        seq_i = (seq_i+1) % seq_len
    return True

def part1():
    instructions = 0
    for line in open("input.txt"):
        for seq_len in range(1, len(line)+1):
            if check_sequence(line.strip(), seq_len):
                instructions += seq_len
                break
    return instructions

def part2():
    with open("input.txt", "r") as file:
        code = "".join(line.strip() for line in file)
    for seq_len in range(1, len(code)+1):
        if check_sequence(code, seq_len):
            return seq_len

if __name__ == "__main__":
    print("Part 1:",part1())
    print("Part 2:",part2())