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

    def part_one(self):
        count = 0
        for i in range(self.x - 1):
            for j in range(self.y - 1):
                count += self.find_squares(i, j)
        return count


solution = Solution(FILENAME)
print(f'Part 1 - squares on the map: {solution.part_one()}')
