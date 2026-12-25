
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #n = len(nums)
        freq = {}
        for num in nums:
            freq[num] = 1 + freq.get(num, 0)
        heap = []
        for key in freq.keys():
            heapq.heappush(heap, (freq[key], key))
            if len(heap) > k:
                heapq.heappop(heap)
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
