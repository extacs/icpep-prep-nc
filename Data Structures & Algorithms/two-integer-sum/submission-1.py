class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, Mrow in enumerate(nums):
            for j, Rrow in enumerate(nums):
                if Mrow + Rrow == target and (i, j) != (j, i):
                    return [i,j]