from collections import Counter
from heapq import nsmallest
from operator import itemgetter
import math
FILENAME = 'input.txt'


def part_one(counter):
    return math.prod(x[0] for x in counter.most_common(3))

def least_common(counter, n):
    return nsmallest(n, counter.items(), key=itemgetter(1))

def part_two(counter):
    return math.prod(x[0] for x in least_common(counter, 3))


counter = Counter()
with open(FILENAME) as file:
    for line in file:
        counter[int(line.strip())] += 1
print(f'Part 1 - product of 3 most common IDs: {part_one(counter)}')
print(f'Part 2 - product of 3 least common IDs: {part_two(counter)}')
