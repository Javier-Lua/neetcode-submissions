from math import sqrt

# done myself
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []
        def dist(x: List[int], y: List[int]) -> float:
            x1, y1 = x
            x2, y2 = y
            return sqrt((x1 - x2)**2 + (y1 - y2)**2)
        for i in range(k):
            point = points[i]
            distance = dist([0,0], point)
            heapq.heappush(max_heap, (-distance, point))
        for j in range(k, len(points)):
            point = points[j]
            distance = dist([0,0], point)
            if distance < -max_heap[0][0]:
                heapq.heappop(max_heap)
                heapq.heappush(max_heap, (-distance, point))
        res = []
        for distance, point in max_heap:
            distance = -distance
            res.append(point)
        return res
        
