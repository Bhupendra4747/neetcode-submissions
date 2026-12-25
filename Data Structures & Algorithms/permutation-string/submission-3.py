class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2): return False
        s1Count = [0]*26
        s2Count = [0]*26

        x = len(s1)
        for i in range(x):
            # create bitmap for s1
            s1Count[ord(s1[i]) - ord('a')] +=1
            s2Count[ord(s2[i])- ord('a')] +=1
        matches = 0
        for i in range(26):
            if s1Count[i] == s2Count[i] : matches += 1
         
        l = 0 
        for r in range(len(s1), len(s2)):

            if matches == 26 : return True
            index_r = ord(s2[r]) - ord('a')
            index_l = ord(s2[l]) - ord('a')
            
            s2Count[index_r] += 1

            if s2Count[index_r] == s1Count[index_r]: # if adding increases count
                matches += 1
            elif s2Count[index_r] == s1Count[index_r] + 1:
                matches -= 1 

            s2Count[index_l] -= 1

            if s2Count[index_l] == s1Count[index_l]: # if matching left added then increase count
                matches += 1
            elif s2Count[index_l]  + 1 == s1Count[index_l]:
                matches -= 1
            l += 1

        return matches == 26;