class Box:
    def __init__(self,v):
        self.value = v

    def __eq__(self, value: object, /) -> bool:
        return self.value == value

a = Box(10)
b = Box(10)

c = None

print(a == b, c is None)