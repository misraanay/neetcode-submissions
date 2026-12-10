class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        
        def isNegative(number):
            return int(number < 0)
        
        stack = []
        for asteroid in asteroids:
            valid = True
            while stack and isNegative(asteroid) != isNegative(stack[-1]):
                if not isNegative(stack[-1]) and isNegative(asteroid):
                    #collision
                    if abs(stack[-1]) > abs(asteroid):
                        valid = False
                        break
                    elif abs(stack[-1]) == abs(asteroid):
                        stack.pop()
                        valid = False
                        break
                    else:
                        stack.pop()
                else:
                    break
            if valid:
                stack.append(asteroid)
        return stack

        

