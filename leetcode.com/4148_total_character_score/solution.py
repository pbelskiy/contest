class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        d = Counter()
        for a, b in zip(chars, limits):
            d[a] = b

        t = 0
        for ch in word:
            if d[ch] > 0:
                d[ch] -= 1
                t += 1

        return t

