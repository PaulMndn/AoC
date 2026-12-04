# Imports
from pathlib import Path
from enum import IntEnum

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
    return raw.strip()


# Logic Section

WAYPOINTS = 'roygbv'

WAYPOINT_POS = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5
}


def next_distance(pos: str, target: str):
    max_steps = 6
    current_pos = WAYPOINT_POS[pos]
    target_pos = WAYPOINT_POS[target]
    steps = target_pos - current_pos
    if steps <= 0:
        steps += 6
    return steps

def count_total_steps(program: str):
    current_pos = "r"
    total_distance = 0
    for w in program:
        total_distance += next_distance(current_pos, w)
        current_pos = w
    return total_distance


def count_occurrances(input):
    counts = {}
    for i in input:
        counts[i] = counts.get(i, 0) + 1
    return counts

def get_next_best_distance(current_pos: str, avail_letters):
    next_try = current_pos
    for _ in range(len(WAYPOINTS)):
        if avail_letters.get(next_try, 0) > 0:
            avail_letters[next_try] -= 1
            return next_try, next_distance(current_pos, next_try)
        next_idx = WAYPOINT_POS[next_try]
        next_try = WAYPOINTS[next_idx - 1]
    raise Exception(f"no next position found for {current_pos=} with {avail_letters=}")
    

# Entrypoint for Part 1 and 2

def part1():
    input = parse("input")
    print(count_total_steps(input))


def part2():
    input = parse("input")
    avail_letters = count_occurrances(input)
    total_distance = 0
    rearranged = []
    pos = "r"
    for _ in range(len(input)):
        pos, steps = get_next_best_distance(pos, avail_letters)
        rearranged.append(pos)
        total_distance += steps
    # print("".join(rearranged))
    print(total_distance)


if __name__ == "__main__":
    part2()