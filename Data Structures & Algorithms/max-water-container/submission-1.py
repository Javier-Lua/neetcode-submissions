from math import inf

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Amount of water between any two bars of heights
        # heights[i] and heights[j] is (j - i) * min(heights[i], heights[j])
        # given j > i. Keep track of the maximum amount at every iteration
        # Keep two pointers on both ends, move the pointer with the lower height
        # towards the center. Every increment/iteration aims to move in the direction
        # of higher amounts.

        def amount(i, j, ht_i, ht_j):
            # Assuming j > i
            return (j - i) * min(ht_i, ht_j)
        
        p1, p2 = 0, len(heights) - 1
        maxAmt = -inf
        while p1 < p2:
            amt = amount(p1, p2, heights[p1], heights[p2])
            maxAmt = max(amt, maxAmt)
            if heights[p1] < heights[p2]:
                p1 += 1
            elif heights[p2] < heights[p1]:
                p2 -= 1
            else:
                p1 += 1
        return maxAmt
        
