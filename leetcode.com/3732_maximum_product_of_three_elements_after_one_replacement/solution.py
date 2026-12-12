class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs)
        return abs(nums[-2]) * abs(nums[-1]) * 10**5

