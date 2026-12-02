class Solution:
    def minOperations(self, s: str) -> int:
        a, b = 0, 0
        for i, number in enumerate(s):
            num = int(number)
            if i % 2 == num:
                b += 1
            else:
                a += 1
        return min(a, b)

        