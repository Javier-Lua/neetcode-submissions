class MedianFinder:

    # Keep two heaps, a min heap (right side) and a max heap (left side)
    def __init__(self):
        self.left, self.right = [], []
        self.size = 0

    def addNum(self, num: int) -> None:
        # Always push to left, then pop from left and push to right
        # to maintain max(left) < min(right).
        # if len(left) > len(right), pop from left
        # and push to right
        heapq.heappush(self.left, -num)
        heapq.heappush(self.right, -heapq.heappop(self.left))
        if len(self.right) > len(self.left):
            heapq.heappush(self.left, -heapq.heappop(self.right))


    def findMedian(self) -> float:

        if len(self.left) > len(self.right):
            return -self.left[0]

        return (-self.left[0] + self.right[0]) / 2
        