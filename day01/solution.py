from math import prod
from pathlib import Path
from collections import Counter

def part1(data):
    counts = Counter(data)
    most_common = [x[0] for x in counts.most_common(3)]
    return prod(most_common)

def part2(data):
    counts = Counter(data)
    least_common = [x[0] for x in counts.most_common()][-3:]

    return prod(least_common)

if __name__ == '__main__':
    data = [int(x) for x in Path("input.txt").read_text().splitlines()]
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))