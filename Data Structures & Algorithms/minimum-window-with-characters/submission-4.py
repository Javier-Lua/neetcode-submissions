from collections import Counter
from math import inf

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        p1, p2 = 0, 0
        h = Counter(t)
        curr = Counter()
        res = (0, inf)
        while p2 < len(s):
            curr[s[p2]] += 1
            while all(curr[k] >= v for k, v in h.items()):
                if (p2 - p1) < (res[1] - res[0]):
                    res = (p1, p2)
                curr[s[p1]] -= 1
                p1 += 1
            p2 += 1
        return "" if res[1] == inf else s[res[0]: res[1] + 1]