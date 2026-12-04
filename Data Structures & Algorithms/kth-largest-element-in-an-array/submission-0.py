import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Keep a min heap of size k
        # hence, heap[0] would give the kth largest number
        # after processing. To process, iterate through
        # nums array, and heap push into the heap.
        # If num is greater than heap[0], heappop and heappush num
        # else if len(heap) < k, heappush, else, continue
        min_heap = []
        for i in range(k):
            heapq.heappush(min_heap, nums[i])
        for j in range(k, len(nums)):
            if not min_heap and len(min_heap) < k:
                heapq.heappush(min_heap, nums[j])
            elif nums[j] > min_heap[0]:
                heapq.heappop(min_heap)
                heapq.heappush(min_heap, nums[j])
            else:
                continue
        return min_heap[0]