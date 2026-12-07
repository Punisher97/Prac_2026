import sys

C = type("C", (), {"var": 100500, "__init__": lambda self, x: setattr(self, "var", x)})


class sole(type):
    def __new__(cls, name, bases, attrs):
        if len(bases) > 1:
            raise TypeError("Cannot have more tan one parent")
        return super().__new__(cls, name, bases, attrs)


class Doubleton(type):
    def __call__(cls, *args, **kwargs):
        if "_pair" not in vars(cls):
            cls._pair = []
        pair = cls._pair
        if len(pair) < 2:
            obj = super().__call__(*args, **kwargs)
            pair.append(obj)
        else:
            obj = pair.pop(0)
            pair.append(obj)
        return obj


if __name__ == "__main__":
    n = sys.argv[1] if len(sys.argv) > 1 else input("Номер упражнения (1–6): ")

    if n == "1":
        print(C.var)
        print(C(123).var)

    elif n == "2":
        class A(metaclass=sole): pass
        class B(A): pass

        for parent in (A, B):
            try:
                class E(parent, int): pass
            except TypeError as e:
                print(e)

    elif n == "3":
        class D(metaclass=Doubleton): pass

        for i in range(7):
            print(D())

    elif n == "4":
        match eval(input()):
            case tuple([int() as x, *_]):
                print(x)
            case tuple([*_, str() as x]):
                print(x)

    elif n == "5":
        for line in sys.stdin:
            match line.split():
                case ["mov", a, b]:
                    print("moving", b, "to", a)
                case [("push" | "pop") as cmd, reg, *rest]:
                    print("pushing" if cmd == "push" else "popping", reg, *rest)
                case [cmd, reg]:
                    print("making", cmd, "with", reg)
                case _:
                    print("Parse error")

    elif n == "6":
        a, b, c = input().split()
        for line in sys.stdin:
            words = line.split()
            match words:
                case [first, *_] if first == a and "yes" in words:
                    print(1)
                case [word] if word == b:
                    print(2)
                case [first, *_, last] if first == c and last == b:
                    print(3)
