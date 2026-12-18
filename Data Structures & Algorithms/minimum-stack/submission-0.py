class MinStack:
    min: list[int]
    arr: list[int]

    def __init__(self) -> None:
        self.min = []
        self.arr = []

    def push(self, val: int) -> None:
        self.min.append(min(val, self.min[-1] if self.min else val))
        self.arr.append(val)

    def pop(self) -> None:
        self.min.pop()
        self.arr.pop()

    def top(self) -> int:
        return self.arr[-1]

    def getMin(self) -> int:
        return self.min[-1]
