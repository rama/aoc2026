from pathlib import Path
from collections import deque, Counter


def distance_travelled(program, pattern, start):
    pattern = deque(pattern)
    total = 0
    for waypoint in program:
        pattern.rotate(-(pattern.index(start) + 1))
        total += pattern.index(waypoint) + 1
        start = waypoint
    return total

def rearrange_program(program, pattern, start):
    order = deque(pattern)
    order.rotate(-(pattern.index(start) + 1))
    order.reverse()
    counts = Counter(program)
    new_program = ""
    for waypoint in order:
        new_program += waypoint * counts[waypoint]
    return new_program

if __name__ == '__main__':
    data = Path("input.txt").read_text()
    pattern = 'roygbv'
    start = 'r'
    print("Part 1:", distance_travelled(data, pattern, start))
    data = rearrange_program(data, pattern, start)
    print("Part 2:", distance_travelled(data, pattern, start))