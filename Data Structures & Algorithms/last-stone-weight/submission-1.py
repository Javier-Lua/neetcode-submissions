import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i, weight in enumerate(stones):
            stones[i] = -weight
        heapq.heapify(stones) # Max heap
        while len(stones) > 1:
            x, y = -heapq.heappop(stones), -heapq.heappop(stones)
            if x == y:
                continue
            elif y < x:
                heapq.heappush(stones, -(x - y))
            else:
                heapq.heappush(stones, -(y - x))
        if stones:
            return -stones[0]
        else:
            return 0