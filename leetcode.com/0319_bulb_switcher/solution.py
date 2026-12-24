class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)

        # b = [1]*n

        # for i in range(1, n, 2):
        #     b[i] = 0
        # print('02', b)

        # for i in range(2, n):
        #     for j in range(i, n, i + 1):
        #         b[j] = int(not b[j])
        #     print(f'{i + 1:02}', b, sum(b))

        # return sum(b)

# 15 -> 3
# 25 -> 5
# 50 -> 7
# 100 -> 10

