class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0 for i in range(len(temperatures))]

        for i, temp in enumerate(temperatures):
            while stack:
                topIdx, topTemp = stack[-1]
                if temp <= topTemp:
                    break
                else:
                    result[topIdx] = i - topIdx
                    stack.pop()
            stack.append((i, temp))
        return result