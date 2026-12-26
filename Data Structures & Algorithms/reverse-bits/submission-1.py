class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for _ in range(32):
            # Extract rightmost bit of n
            bit = n & 1
            # Append bit to rightmost of result
            # 0 << 1 == 0
            result = (result << 1) | bit
            # shift n right by one
            n >>= 1
        return result
