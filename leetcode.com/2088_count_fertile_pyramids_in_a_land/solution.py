class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        
        def get(y, x, d):
            t = 0            
            n = 3

            while 0 <= x - 1 < w and 0 <= y + d < h:
                y += d
                x -= 1

                if x + n > w or prefix[y][x + n] - prefix[y][x] != n:
                    break

                t += 1
                n += 2

            return t

        h, w, t = len(grid), len(grid[0]), 0

        prefix = []
        for y in range(h):
            a = [0]
            for x in range(w):
                a.append(a[-1] + grid[y][x])
            prefix.append(a)

        for y in range(h):
            for x in range(w):
                if grid[y][x] == 1:
                    t += get(y, x, +1) + get(y, x, -1)

        return t

