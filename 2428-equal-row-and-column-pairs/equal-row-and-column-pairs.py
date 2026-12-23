class Solution(object):
    def equalPairs(self, grid):
        n = len(grid)
        count = 0

        for i in range(n):
            for j in range(n):
                column = []

                for k in range(n):
                    column.append(grid[k][j])

                if grid[i] == column:
                    count += 1

        return count