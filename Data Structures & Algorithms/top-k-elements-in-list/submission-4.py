import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = []
        freq_count = {}

        for n in nums:
            freq_count[n] = freq_count.get(n,0) + 1;
        
        #insert into min heap of size k based on frequencies
        heap = []
        for num, freq in freq_count.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        for i in range(k):
            ans.append(heapq.heappop(heap)[1])

        return ans
