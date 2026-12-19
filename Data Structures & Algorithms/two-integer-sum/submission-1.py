class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lenz = len(nums)
        r = range(lenz)
        for i in r:
            for j in range(i+1, lenz):
                if nums[i] + nums[j] == target:
                    return [i, j]
        