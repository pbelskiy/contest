class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return 1

        t = 0

        if nums[0] >= nums[1]:
            t += 1
        if nums[-1] >= nums[-2]:
            t += 1

        for i in range(1, len(nums) - 1):
            if (nums[i - 1] + nums[i + 1]) / 2 <= nums[i]:
                t += 1

        return t

