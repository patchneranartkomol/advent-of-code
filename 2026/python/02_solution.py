FILENAME = 'input.txt'
WAYPOINTS = 'roygbv'

with open(FILENAME) as file:
    program = [line.strip() for line in file][0]

def _distance(a, b):
    if a == b:
        return 6
    i, j = WAYPOINTS.find(a), WAYPOINTS.find(b)
    if i < j:
        return j - i
    return 6 - i + j

def part_one(program):
    pos = 'r'
    total = 0
    for wp in program:
        total += _distance(pos, wp)
        pos = wp
    return total

print(f'Part 1 - distance travelled: {part_one(program)}')
