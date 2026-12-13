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


        # for num, qty in sorted(nums_dict.items()):
        #     if qty in sorted_valuesAsKey
        #         sorted_valuesAsKey[qty] = num
        #     print(qty, num)
            
        sorted_list = list(sorted(nums_dict.items(), key=lambda item: item[1], reverse=True)[:k])
        
        return list(k for k,_ in sorted_list)
        
        
        

        