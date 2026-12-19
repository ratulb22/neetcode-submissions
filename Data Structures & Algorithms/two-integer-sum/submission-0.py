from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_range = len(nums)
        for i in range(nums_range):
            for j in range(i + 1, nums_range):
                if nums[i] + nums[j] == target:
                    return [i, j]
        return ["error"]


        