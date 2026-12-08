class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cached = {}
        cached_sum = 0
        after_sum = 0 

        for lett in s:
            if lett in cached:
                cached[lett] += 1
                continue
            cached[lett] = 1
            cached_sum += 1
        
        for lett in t: 
            if lett in cached:
                cached[lett] += 1
                continue
            cached[lett] = 1
            after_sum += 1

        if cached_sum != after_sum:
            return True

        return False

        # for char, value in cached.items():
        #     print(char, value)