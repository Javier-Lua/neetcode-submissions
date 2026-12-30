class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix, suffix = [0 for _ in range(len(nums))], [0 for _ in range(len(nums))]
        prefix[0], suffix[-1] = nums[0], nums[-1]
        for i in range(1, len(nums)):
            prefix[i], suffix[-i - 1] = prefix[i - 1] * nums[i], suffix[-i] * nums[-i - 1]
        output = [suffix[1]]
        for i in range(1, len(nums) - 1):
            output.append(prefix[i - 1] * suffix[i + 1])
        output.append(prefix[-2])
        return output