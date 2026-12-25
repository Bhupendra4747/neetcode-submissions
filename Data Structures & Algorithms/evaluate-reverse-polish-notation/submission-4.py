class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        st = []
        for t in tokens:
            if t in ('+', '-','*','/'):
                tmp1 = st.pop()
                tmp2 = st.pop()
                if t == '+': st.append(tmp2 + tmp1)
                elif t == '-': st.append(tmp2 - tmp1)
                elif t == '*': st.append(tmp2 * tmp1)
                else: st.append(int(tmp2 / tmp1))
            else:
                st.append(int(t))

        return st[-1]