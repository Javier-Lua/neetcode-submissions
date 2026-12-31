from collections import Counter

# This version makes more sense to me
# Relook?

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Keep a counter, keeping the frequency of the characters in
        # the sliding window. No. of replacements needed is length of
        # window - highest frequency character in window. Keep track
        # of the maximum frequency at every window iteration.
        # Move up p2 when no. of replacements <= k. Move up p1 when
        # no. of replacements > k.
        freq = Counter()
        p1, p2 = 0, 0
        freq[s[p1]] += 1
        max_freq = (s[p1], freq[s[p1]]) # (char, count)
        max_length = 1

        def replacements(p1, p2, max_freq):
            return p2 - p1 + 1 - max_freq[1]

        while p2 < len(s):
            while replacements(p1, p2, max_freq) <= k and p1 >= 0 and p2 < len(s): # valid
                max_length = max(p2 - p1 + 1, max_length)
                if p2 == len(s) - 1:
                    p2 += 1
                    break
                p2 += 1
                freq[s[p2]] += 1
                if freq[s[p2]] > max_freq[1]:
                    max_freq = (s[p2], freq[s[p2]])
            while replacements(p1, p2, max_freq) > k and p1 >= 0 and p2 < len(s): # invalid, so don't update max_length
                freq[s[p1]] -= 1
                max_char = max(freq, key=freq.get) # O(26)
                max_freq = (max_char, freq[max_char])
                p1 += 1
        return max_length
                


