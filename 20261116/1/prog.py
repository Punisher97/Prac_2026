from collections import UserString


class DivStr(UserString):
    def __init__(self, seq=""):
        super().__init__(seq)

    def __floordiv__(self, n):
        width = len(self) // n
        for i in range(n):
            start = i * width
            yield self[start:start + width]

    def __mod__(self, n):
        width = len(self) // n
        return self[width * n:]


if __name__ == "__main__":
    import sys
    exec(sys.stdin.read())
