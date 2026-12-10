class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        
        stack = []
        maxArea = 0

        for idx, height in enumerate(heights):
            earliest = idx
            while stack and stack[-1][1] > height:
                i, h = stack.pop()
                maxArea = max(maxArea, h * (idx-i))
                earliest = i
            stack.append((earliest, height))

        # update max with each height strectched to the end
        for idx, height in stack:
            maxArea = max(maxArea, height * (len(heights)-idx))
        return maxArea