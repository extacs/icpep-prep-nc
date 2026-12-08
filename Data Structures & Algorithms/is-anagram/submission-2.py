class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hS, tS = {},{}

        for x in range(len(s)):
            hS[s[x]] = 1 + hS.get(s[x], 0)
            tS[t[x]] = 1 + tS.get(t[x], 0)

        for c in hS:
            if hS != tS:
                return False
        return True
                    
        