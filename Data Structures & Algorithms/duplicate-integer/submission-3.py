class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        truthTables = {}

        hashset = set()

        for n in nums:
            if n in hashset:
                return True
            hashset.add(n)
        return False
        # for i in nums:
        #     if i not in truthTables:
        #         truthTables[i] = 0
        #     truthTables[i] += 1
        
        # return any(n > 1 for n in truthTables.values())