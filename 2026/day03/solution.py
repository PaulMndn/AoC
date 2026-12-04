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
    raw = raw.split('\n')
    matrix = [list(row) for row in raw]
    # return Forrest(matrix)
    trees = set()
    for y in range(len(matrix)):
        for x in range(len(matrix)):
            if matrix[y][x] == "#":
                trees.add((y, x))
    return len(matrix), trees


# Logic Section

# class Forrest():
#     def __init__(self, matrix):
#         self.map = matrix
#         self.size = len(self.map)

#     def is_tree(self, pos):
#         y, x = pos
#         return self.map[y][x] == "#"

#     def _next_pos(self, pos):
#         y, x = pos
#         x = (x + 1) % self.size
#         if x == 0:
#             y = (y + 1) % self.size

#         if x == self.size - 1:          # in last col, no squares possible
#             return self._next_pos((y,x))
#         if y == self.size - 1:          # in last row, no squares possible
#             raise StopIteration
#         return y, x

#     def next_tree(self, pos):
#         while True:
#             pos = self._next_pos(pos)
#             if self.is_tree(pos):
#                 return pos

#     def is_square(self, pos, size):
#         y, x = pos
#         corners = [self.is_tree((y, x)),
#                    self.is_tree((y, x+size)),
#                    self.is_tree((y+size, x)),
#                    self.is_tree((y+size, x+size))]
#         return all(corners)


def count_squares(trees, size, allow_rotation=False):
    count = 0
    for y, x in trees:
        for edge in range(1, size):
            if ((y, x+edge) in trees
                and (y+edge, x) in trees
                and (y+edge, x+edge) in trees):
                count += 1
            if allow_rotation and edge > 1:
                count += count_rotated_squares((y, x), trees, edge)
        
    return count


def count_rotated_squares(pos, trees, edge):
    count = 0
    y, x = pos
    for angle in range(1, edge):
        corner_e = (y + angle, x + edge - angle)
        corner_se = (y + edge, x + edge - 2 * angle)        # based on corner_e, but: y + edge - angle, x - angle
        corner_s = (y + edge - angle, x - angle)
        if (corner_e in trees
            and corner_se in trees
            and corner_s in trees):
            count += 1
    return count


# Entrypoint for Part 1 and 2

def part1():
    size, trees = parse("input")
    count = count_squares(trees, size)
    print(count)

def part2():
    size, trees = parse("input")
    count = count_squares(trees, size, allow_rotation=True)
    print(count)


# main call

if __name__ == "__main__":
    part1()
    part2()