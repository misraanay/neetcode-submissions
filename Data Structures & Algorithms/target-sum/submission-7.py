class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)

        dp = [{} for i in range(len(nums))]

        def countWays(i, t):
            if i == n:
                return int(t == 0)
            if dp[i].get(t, -1) != -1:
                return dp[i][t]
            c1 = countWays(i+1, t-nums[i])
            c2 = countWays(i+1, t+nums[i])
            dp[i][t] = c1 + c2
            return c1+c2

        return countWays(0, target)
