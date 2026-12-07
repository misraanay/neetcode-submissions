class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = sorted(zip(position, speed), reverse=True)
        stack = []

        for i, (p, s) in enumerate(cars):
            hours = (target - p)/s
            if not stack or (stack and stack[-1] < hours):
                stack.append(hours)
        return len(stack)