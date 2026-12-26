class Solution:

    # IMPORTANT:
    # If two paths reach the same state, and all future decisions depend only on that state, you only need to explore it once.
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums) % 2 != 0:
            return False
        target = sum(nums) // 2
        queue = deque([(nums[0], 0)]) # Will definitely be in one of the subsets
        visited = set()
        visited.add((nums[0], 0))
        while queue:
            curr, pos = queue.popleft()
            if curr == target:
                return True
            elif curr > target:
                continue
            else:
                if pos + 1 < len(nums):
                    # Choose whether to include or exclude the next index
                    if (curr, pos + 1) not in visited:
                        queue.append((curr, pos + 1)) #exclude the next index
                        visited.add((curr, pos + 1))
                    if (curr + nums[pos + 1], pos + 1) not in visited:
                        queue.append((curr + nums[pos + 1], pos + 1)) #include the next index
                        visited.add((curr + nums[pos + 1], pos + 1))
        return False
            