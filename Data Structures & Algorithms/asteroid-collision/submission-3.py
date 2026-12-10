class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        
        def isNegative(number):
            return int(number < 0)
        
        stack = []
        for asteroid in asteroids:
            valid = True
            while stack and asteroid < 0 and stack[-1] > 0:
                if abs(stack[-1]) > abs(asteroid):
                    valid = False
                    break
                elif abs(stack[-1]) == abs(asteroid):
                    stack.pop()
                    valid = False
                    break
                else:
                    stack.pop()
            if valid:
                stack.append(asteroid)
        return stack

        

