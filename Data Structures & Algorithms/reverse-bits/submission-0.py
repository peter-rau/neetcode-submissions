class Solution:
    def reverseBits(self, n: int) -> int:
        shift = 0

        result = 0
        for shift in range(0, 32):
            v = n >> shift
            v = v & 1 # mask
            v = v << (31 - shift)
            result = result ^ v

        return result


