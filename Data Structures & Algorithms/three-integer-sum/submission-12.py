class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # We can have duplicate numbers, as long as they are not the same
        # number. Sort the numbers first so same numbers are together.
        # [-1,0,1,2,-1,-4] -> [-4, -1, -1, 0, 1, 2]
        nums.sort()
        res = []
        for p1 in range(len(nums) - 2):
            if p1 > 0 and nums[p1] == nums[p1 - 1]:
                continue
            p2, p3 = p1 + 1, len(nums) - 1
            while p2 < p3:
                total = nums[p1] + nums[p2] + nums[p3]
                if total == 0:
                    res.append([nums[p1], nums[p2], nums[p3]])
                    curr = nums[p2]
                    while p2 < len(nums) and nums[p2] == curr:
                        p2 += 1
                elif total > 0:
                    p3 -= 1
                else:
                    p2 += 1
        return res
