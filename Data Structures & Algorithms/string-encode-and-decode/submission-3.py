class Solution:

    def encode(self, strs: List[str]) -> str:
        
        temp = []
        for s in strs:
            temp.append(str(len(s)) + '#' + s)
            
        # print("".join(temp))
        return "".join(temp)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j +=1
            num = int(s[i:j]) # this need to be modified for > 10

            res.append(s[(j+1):(j+num+1)])
            i = j+num+1
        return res