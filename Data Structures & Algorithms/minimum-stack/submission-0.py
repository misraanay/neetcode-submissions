class MinStack:

    def __init__(self):
        self.stack = []
        self.prefix = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if self.prefix:
            self.prefix.append(min(self.prefix[-1], value))
        else:
            self.prefix.append(value)

    def pop(self) -> None:
        self.stack.pop()
        self.prefix.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.prefix[-1]
        