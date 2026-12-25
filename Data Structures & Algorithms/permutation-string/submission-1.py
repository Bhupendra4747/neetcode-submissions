class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False

        x = len(s1)
        for i in range(len(s2)-x+1):
            if(sorted(s2[i:i+x:1]) == sorted(s1)):
                return True

        return False;