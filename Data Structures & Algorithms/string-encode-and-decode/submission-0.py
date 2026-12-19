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
            if s[1] != "#":
                break
            i = int(s[0])
            # print(s[2:i+2])
            decompiled.append(s[2:i+2])
            s = s[i+2:]
            print(s)
        # print("final s:" + s)
        # print(decompiled)
        return decompiled    
        # print(s[0:2])
