class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cached = {}
        cached_len = 0
        cached_sum = 0
        after_len = 0
        after_sum = 0 

        if len(s) != len(t):
            return False

        for lett in s:
            if lett in cached:
                cached[lett] += 1
                continue
            cached[lett] = 1
        
        for char, val in cached.items():
            cached_sum += val
            print(char, val)

        cached_len = len(cached.items())

        for lett in t: 
            if lett in cached:
                cached[lett] += 1
                continue
            cached[lett] = 1

        for char, val in cached.items():
            after_sum += val
            print(char, val)

        after_len = len(cached.items())

        if cached_sum != after_sum and cached_len == after_len:
            return True

        return False
