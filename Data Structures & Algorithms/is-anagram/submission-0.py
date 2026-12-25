class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        charCount = [0]*26
        j = len(s)
        for i in range(j):
            charCount[ord(s[i])- ord('a')] = charCount[ord(s[i])-ord('a')] + 1
            charCount[ord(t[i])- ord('a')] = charCount[ord(t[i])-ord('a')] - 1
        for i in charCount:
            if i != 0: 
                return False
        return True

        