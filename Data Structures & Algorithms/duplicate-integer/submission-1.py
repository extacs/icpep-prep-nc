class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        truthTables = {}

        for i in nums:
            if i not in truthTables:
                truthTables[i] = 0
            truthTables[i] += 1
        print(truthTables.values())
        
        return any(n > 1 for n in truthTables.values())