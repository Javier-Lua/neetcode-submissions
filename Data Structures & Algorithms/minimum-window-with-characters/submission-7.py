from collections import Counter
from math import inf

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        p1, p2 = 0, 0
        h = Counter(t)
        curr = Counter()
        res = (0, inf)
        required = len(set(t))
        formed = 0
        while p2 < len(s):
            curr[s[p2]] += 1
            if s[p2] in h and h[s[p2]] == curr[s[p2]]:
                formed += 1
            while formed == required:
                if (p2 - p1) < (res[1] - res[0]):
                    res = (p1, p2)
                curr[s[p1]] -= 1
                if s[p1] in h and h[s[p1]] > curr[s[p1]]:
                    formed -= 1
                p1 += 1
            p2 += 1
        return "" if res[1] == inf else s[res[0]: res[1] + 1]