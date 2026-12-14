from collections import Counter
FILENAME = 'input.txt'
WAYPOINTS = 'roygbv'
WAYPOINT_COUNT = len(WAYPOINTS)

with open(FILENAME) as file:
    program = [line.strip() for line in file][0]

def _distance(a, b):
    if a == b:
        return WAYPOINT_COUNT
    i, j = WAYPOINTS.find(a), WAYPOINTS.find(b)
    if i < j:
        return j - i
    return WAYPOINT_COUNT - i + j

# Greedily return the furthest waypoint in the remaining instructions.
def _find_next(pos, counts):
    distances = [(wp, _distance(pos, wp)) for wp in counts.keys()]
    return max(distances, key=lambda wp: wp[1])

def part_one(program):
    pos = 'r'
    total = 0
    for wp in program:
        total += _distance(pos, wp)
        pos = wp
    return total

def part_two(program):
    total = 0
    counts = Counter(program)
    pos = 'r'
    while counts:
        total += counts.pop(pos, 0) * WAYPOINT_COUNT
        if not counts:
            break
        pos, dist = _find_next(pos, counts)
        total += dist
        counts[pos] -= 1
    return total

print(f'Part 1 - distance travelled: {part_one(program)}')
print(f'Part 2 - max distance: {part_two(program)}')
