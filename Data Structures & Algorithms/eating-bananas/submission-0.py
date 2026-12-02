class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def canEat(speed, piles, h):
            time = sum([math.ceil(x/speed) for x in piles])
            return time <= h

        low = 1
        high = max(piles)


        while low < high:
            m = math.floor((low+high)/2)
            if canEat(m, piles, h):
                high = m
            else:
                low = m+1
        return low