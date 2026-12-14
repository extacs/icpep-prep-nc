class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sumIndex = []
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[i] + nums[j] == target and i != j:
                    sumIndex.append(i)
                    sumIndex.append(j)
                    break
            break
        return sumIndex