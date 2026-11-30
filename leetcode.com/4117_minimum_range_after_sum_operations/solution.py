class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        return min(
            max(a, b, c) - min(a, b, c),
            max(b + c, b, c) - min(b + c, b, c),
            max(a, a + c, c) - min(a, a + c, c),
            max(a, b, a + b) - min(a, b, a + b),
        )

