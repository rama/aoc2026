from pathlib import Path
from collections import deque

def part1(program, pattern, start):
    pattern = deque(pattern)
    total = 0
    for waypoint in program:
        pattern.rotate(-(pattern.index(start) + 1))
        total += pattern.index(waypoint) + 1
        start = waypoint
    return total

def part2(data):
    pass

if __name__ == '__main__':
    data = Path("input.txt").read_text()
    pattern = 'roygbv'
    start = 'r'
    print("Part 1:", part1(data, pattern, start))
    print("Part 2:", part2(data))