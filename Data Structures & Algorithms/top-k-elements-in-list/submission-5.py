import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter()
        heap = []
        for num in nums:
            counter[num] += 1
        for num in set(nums): # To prevent overriding other values when encountering the max freq value multiple times for e.g.
            if len(heap) < k:
                heapq.heappush(heap, (counter[num], num))
            else:
                peek = heap[0]
                count = peek[0]
                if count < counter[num]:
                    heapq.heappop(heap)
                    heapq.heappush(heap, (counter[num], num))
        res = []
        for _, num in heap:
            res.append(num)
        return res
