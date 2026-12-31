class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # while contain duplicates, move left pointer
        # while does not contain duplicates, move right pointer
        # keep a set to lookup duplicates
        curr = set()
        max_length = 0
        left, right = 0, 0
        curr_length = 0
        while right < len(s):
            while right < len(s) and not s[right] in curr:
                curr.add(s[right])
                curr_length += 1
                max_length = max(curr_length, max_length)
                right += 1
            while right < len(s) and s[right] in curr:
                curr.remove(s[left])
                left += 1
                curr_length -= 1
        return max_length
        
