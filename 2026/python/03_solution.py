FILENAME = 'input.txt'


class Solution:
    def __init__(self, filename):
        self.map = []
        with open(filename) as file:
            for line in file:
                self.map.append(line.strip())
        self.x, self.y = len(self.map), len(self.map[0])

    def find_squares(self, i, j):
        if self.map[i][j] == '.':
            return 0
        count = 0
        sizes = self.x - max(i, j)
        for s in range(1, sizes):
            a, b, c, d = self.map[i][j], self.map[i + s][j], self.map[i][j + s], self.map[i + s][j + s]
            if all(p == '#' for p in (a, b, c, d)):
                count += 1
        return count

    def find_rotated_squares(self, i, j):
        if self.map[i][j] == '.':
            return 0
        count = 0
        sizes = self.x - i
        # iterate over sizes and all rotations at each size
        for s in range(1, sizes):
            for a, b, c, d in self.generate_square_coordinates(i, j, s):
                if all(p == '#' for p in (self.map[a[0]][a[1]], self.map[b[0]][b[1]], self.map[c[0]][c[1]], self.map[d[0]][d[1]])):
                    count += 1
        return count

    def generate_square_coordinates(self, i, j, s):
        points = []
        # tilt = 0 is the upright square
        for tilt in range(s):
            a = i, j
            b = i + s - tilt, j - tilt
            c = i + tilt, j + s - tilt
            d = i + s, j + s - (2 * tilt)
            # b only moves further left as tilt grows
            if b[1] < 0:
                break
            # c is the rightmost corner, and moves back towards the grid as tilt grows
            if c[1] >= self.y:
                continue
            points.append((a, b, c, d))
        return points

    def part_one(self):
        count = 0
        for i in range(self.x - 1):
            for j in range(self.y - 1):
                count += self.find_squares(i, j)
        return count

    def part_two(self):
        count = 0
        for i in range(self.x - 1):
            for j in range(self.y - 1):
                count += self.find_rotated_squares(i, j)
        return count


solution = Solution(FILENAME)
print(f'Part 1 - squares on the map: {solution.part_one()}')
print(f'Part 2 - squares (including rotated) on the map: {solution.part_two()}')
