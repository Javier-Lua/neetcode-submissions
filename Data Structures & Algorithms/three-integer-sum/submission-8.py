class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # We can have duplicate numbers, as long as they are not the same
        # number. Sort the numbers first so same numbers are together.
        # [-1,0,1,2,-1,-4] -> [-4, -1, -1, 0, 1, 2]
        nums.sort()
        res = []
        p1 = 0
        while p1 < len(nums) - 2:
            inr = 0
            p2, p3 = p1 + 1, len(nums) - 1
            while p2 < p3:
                if nums[p1] + nums[p2] + nums[p3] == 0:
                    res.append([nums[p1], nums[p2], nums[p3]])
                    curr = nums[p2]
                    while p2 < len(nums) and nums[p2] == curr:
                        p2 += 1
                elif nums[p1] + nums[p2] + nums[p3] > 0:
                    curr = nums[p3]
                    while p3 >= 0 and nums[p3] == curr:
                        p3 -= 1
                else:
                    curr = nums[p2]
                    while p2 < len(nums) and nums[p2] == curr:
                        p2 += 1
            curr = nums[p1]
            while p1 < len(nums) and nums[p1] == curr:
                p1 += 1
        return res
