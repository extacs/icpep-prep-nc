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


        for num, qty in sorted(nums_dict.items()):
            sorted_valuesAsKey[qty] = num
            print(qty, num)
            
        sorted_list = list(sorted(sorted_valuesAsKey.items(), reverse=True))
        final_list = []
        for qty, num in sorted_list[:k]:
            final_list.append(num)
            # print(qty, num)
            
        return final_list
        
        
        

        