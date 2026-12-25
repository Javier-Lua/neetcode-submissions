class Solution:
    # Two Pointer method
    def longestPalindrome(self, s: str) -> str:
        # To check if a string is a palindrome, two pointers
        # from both ends come to the middle, checking same character
        # per position. A palindrome's centre has either one or two
        # characters. Run through the string as a single pointer, and
        # fan out to the left and right, keeping track of the longest
        # palindrome discovered so far, then do the same with double pointers.
        # Return the longest palindromic substring
        longest = ""
        for i in range(len(s)):
            p1, p2 = i, i
            while p1 >= 0 and p2 < len(s):
                if s[p1] == s[p2]:
                    if p2 - p1 + 1 > len(longest):
                        longest = s[p1:p2 + 1]
                else:
                    break
                p1 -= 1
                p2 += 1
        for j in range(len(s) - 1):
            k = j + 1
            p1, p2 = j, k
            while p1 >= 0 and p2 < len(s):
                if s[p1] == s[p2]:
                    if p2 - p1 + 1 > len(longest):
                        longest = s[p1:p2 + 1]
                else:
                    break
                p1 -= 1
                p2 += 1
        return longest