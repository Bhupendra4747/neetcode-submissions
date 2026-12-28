class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0]*n

        st = []
        for i in range(n-1,-1,-1):
            while(st and st[-1][0] <= temperatures[i] ):
                st.pop()
            
            if (st):
                res[i] = st[-1][1] - i
            else:
                res[i] = 0
            st.append((temperatures[i], i))
        return res