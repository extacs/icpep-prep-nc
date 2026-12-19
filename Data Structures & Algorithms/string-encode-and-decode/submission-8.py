class Solution:
    def encode(self, strs: List[str]) -> str:
        compiled = ""
        for x in strs:
            compiled += str(len(x)) + "#" + x 
        # print(compiled)
        return compiled     


    def decode(self, s: str) -> List[str]:
        decompiled = []
        while s:
            i, remaining = s.split("#",1)
            # s = s[1:]
            print(s)
            i = int(i)
            # if s[0] != "#":
            #     break
            decompiled.append(s[2:i+2])
            s = s[i+2:]
            # print(s)
        print(decompiled)
        return decompiled    
