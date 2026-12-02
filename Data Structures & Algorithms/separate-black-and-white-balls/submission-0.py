class Solution:
    def minimumSteps(self, s: str) -> int:
        res = 0
        blackSeen = 0
        for ball in s:
            if ball == "0":
                res += blackSeen
            else:
                blackSeen += 1
        return res