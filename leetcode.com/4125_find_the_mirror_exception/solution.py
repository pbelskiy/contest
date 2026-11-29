class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s = set(nums)
        for n in s:
            if int(str(n)[::-1]) not in s:
                return n
        return -1

