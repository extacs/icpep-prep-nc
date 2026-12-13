class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_dict = {}
        sorted_valuesAsKey = {}

        if len(nums) == 0:
            return list([])

        for digit in nums:
            if digit not in nums_dict:
                nums_dict[digit] = 0
            nums_dict[digit] += 1


        for dig, val in sorted(nums_dict.items()):
            sorted_valuesAsKey[val] = dig
            
        print(list(sorted_valuesAsKey.items()))
        return list(sorted(sorted_valuesAsKey.values(), reverse = True)[:k])
        
        
        

        