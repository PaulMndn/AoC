# Imports
from pathlib import Path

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


# Logic Section

...


# Entrypoint for Part 1 and 2

def part1():
    input = parse("example")


def part2():
    input = parse("example")


# main call

if __name__ == "__main__":
    part1()
    part2()
