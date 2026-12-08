class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        word1 = {}
        word2 = {}
        isAnagram = False

        for lett in s:
            if lett in word1:
                word1[lett] += 1
                continue
            word1[lett] = 1

        for lett in t: 
            if lett in word2:
                word2[lett] += 1
                continue
            word2[lett] = 1

        if len(word1.items()) != len(word2.items()):
            return False
            
        for char, val in word1.items():
            if val == word2.get(char):
                isAnagram = True
                continue
            isAnagram = False


        for char, val in word1.items():
            print(char, val)
        print("\n")
        for char, val in word2.items():
            
            print(char, val)

        return isAnagram
