import heapq

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # Use a max heap with index to track whether the max value
        # is still in the window
        heap = []
        res = []
        for i in range(k):
            heapq.heappush(heap, (-nums[i], i))
        res.append(-heap[0][0])
        p1, p2 = 0, k - 1
        while p2 < len(nums) - 1:
            p1 += 1
            p2 += 1
            heapq.heappush(heap, (-nums[p2], p2))
            max_val, ind = (-heap[0][0], heap[0][1])
            if p1 <= ind <= p2:
                res.append(max_val)
            else:
                neg_max_val = -max_val
                while not p1 <= ind <= p2:
                    neg_max_val, ind = heapq.heappop(heap)
                heapq.heappush(heap, (neg_max_val, ind))
                res.append(-neg_max_val)
        return res