class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sumIndex = []
        for i in nums:
            for j in nums:
                if i + j == target:
                    sumIndex.append(nums.index(i))
                    sumIndex.append(nums.index(j))
                    break
            break
        return sumIndex