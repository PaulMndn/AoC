# Imports
from pathlib import Path
import textwrap

# Loader

def load(mode):
    root = Path(__file__).parent
    if mode == "example":
        file = root/"example.txt"
    elif mode == "input":
        file = root/"input.txt"
    else:
        ValueError(f"The following is not a recognized mode to load: {mode}")
    
    with open(file, "r") as file:
        return file.read()


# Parse input

def parse(mode):
    raw = load(mode)
    return raw.split('\n')


# Logic Section

def is_pattern_possible(code, length):
    splits = textwrap.wrap(code, length)

    if (a := len(splits[0])) != (b := len(splits[-1])):
        splits[-1] += '?' * (a - b)     # equalize length of last split if necessary
    
    for i in range(len(splits[0])):
        different_letters_at_pos = {split[i] for split in splits}
        different_letters_at_pos -= {'?'}
        if len(different_letters_at_pos) > 1:
            return False
    return True

def find_least_instructions(code):
    if all((i == '?' for i in code)):
        return 1
    for l in range(1, len(code)):
        if is_pattern_possible(code, l):
            return l
    
    return len(code)    # shouldn't reach this, but just to be safe


# Entrypoint for Part 1 and 2

def part1():
    codes = parse("input")
    total_instructions = 0
    for code in codes:
        total_instructions += find_least_instructions(code)
    print(total_instructions)


def part2():
    code = "".join(parse("input"))
    print(find_least_instructions(code))


# main call

if __name__ == "__main__":
    part1()
    part2()
