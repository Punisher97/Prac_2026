import sys
from types import FunctionType


def trace(method):
    def wrapped(self, *args, **kwargs):
        print(f"{method.__name__}: {args}, {kwargs}")
        return method(self, *args, **kwargs)
    return wrapped


class dump(type):
    def __new__(cls, name, bases, attrs):
        for key, value in attrs.items():
            if isinstance(value, FunctionType):
                attrs[key] = trace(value)
        return super().__new__(cls, name, bases, attrs)


if __name__ == "__main__":
    exec(sys.stdin.read())
