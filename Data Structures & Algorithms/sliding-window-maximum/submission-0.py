
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        q = collections.deque()  #storing indices
        l = 0
        r = 0
        while r < len(nums):
            # popping smaller values from q
            while q and nums[q[-1]] < nums[r]:
                q.pop() #  removes from back

            q.append(r)

            if l > q[0]:
                q.popleft()
            
            if (r+1) >= k:
                output.append(nums[q[0]])
                l +=1 
            r += 1
        return output


        

        