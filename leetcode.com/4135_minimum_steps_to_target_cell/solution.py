class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        q, v = deque([(target[0], target[1], 0)]), set()
        h, w = len(grid), len(grid[0])

        while q:
            y, x, s = q.popleft()

            # outside
            if (not (0 <= y < h)) or (not (0 <= x < w)):
                return s

            # up
            if grid[y][x] & (1 << 0) and (y - 1, x) not in v:
                v.add((y - 1, x))
                q.append((y - 1, x, s + 1))

            # right
            if grid[y][x] & (1 << 1) and (y, x + 1) not in v:
                v.add((y, x + 1))
                q.append((y, x + 1, s + 1))

            # down
            if grid[y][x] & (1 << 2) and (y + 1, x) not in v:
                v.add((y + 1, x))
                q.append((y + 1, x, s + 1))

            # left
            if grid[y][x] & (1 << 3) and (y, x - 1) not in v:
                v.add((y, x - 1))
                q.append((y, x - 1, s + 1))

        return -1

