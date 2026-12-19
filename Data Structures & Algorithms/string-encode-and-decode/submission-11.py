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
            s = s[:len(i)] + s[len(i)+1:] 
            # print(s)
            # if s[0] != "#":
            #     break
            decompiled.append(s[len(i):int(i)+len(i)])
            # print("befr:  " + s)
            s = s[int(i)+len(i):]
            # print("afer:  " + s)
        # print(decompiled)
        return decompiled    
