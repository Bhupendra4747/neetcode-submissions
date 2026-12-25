
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #n = len(nums)
        freq = {} # dictionary
        for num in nums:
            freq[num] = 1 + freq.get(num, 0)
        heap = [] # extention of list
        for key in freq.keys():
            heapq.heappush(heap, (freq[key], key)) # use negative number for maxheap
            if len(heap) > k:
                heapq.heappop(heap)
        res = []
        for i in range(k):
            res.append(heapq.heappop(heap)[1])
        return res
