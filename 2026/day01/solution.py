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
    return [int(i.strip()) for i in raw.split('\n')]


# Logic Section

def count_ids(lst):
    counts = {}
    for i in lst:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1
    return counts

def ranked_ids(counts, limit):
    sorted_counts = sorted(counts.items(), key=lambda i: i[1], reverse=True)
    return [id for id, count in sorted_counts[limit[0]:limit[1]]]

def product(l):
    # recursive, cause why not
    if len(l) == 1:
        return l[0]
    l[0] *= l.pop(1)
    return product(l)


# Entrypoint for Part 1 and 2

def part1():
    input = parse("input")
    counts = count_ids(input)
    top_ids = ranked_ids(counts, (0, 3))
    print(product(top_ids))

def part2():
    input = parse("input")
    counts = count_ids(input)
    least_ids = ranked_ids(counts, (-3, len(counts)))
    print(product(least_ids))


if __name__ == "__main__":
    # part1()
    part2()