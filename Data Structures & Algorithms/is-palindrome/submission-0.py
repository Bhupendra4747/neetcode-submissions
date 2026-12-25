class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = len(s)
        j = n-1
        i = 0
        while( i <= j):
            if s[i].isalnum() and s[j].isalnum() :
                if s[i].lower() == s[j].lower():
                    i+=1
                    j-=1
                    continue
                else:
                    return False
            elif not s[i].isalnum():
                if i+1 <= n: i+=1
                continue
            elif not s[j].isalnum():
                if j-1 >= 0: j-=1
                continue
            else:
                if i+1 <= n : i+=1
                if j-1 >= 0 : j-=1
        return True
        