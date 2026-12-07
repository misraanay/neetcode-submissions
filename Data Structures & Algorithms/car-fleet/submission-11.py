class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        count = 0
        stack = []
        cars = sorted(zip(position, speed), reverse=True)
        for i, (p, s) in enumerate(cars):
            hours = (target - p)/ s
            if stack and stack[0] < hours:
                count += 1
                stack = [hours]
            else:
                stack.append(hours)
        return count + 1