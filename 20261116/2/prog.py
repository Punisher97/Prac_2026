import math
from numbers import Real


class InvalidInput(Exception):
    pass


class BadTriangle(Exception):
    pass


def triangleSquare(inStr):
    try:
        (x1, y1), (x2, y2), (x3, y3) = eval(inStr)
    except Exception as error:
        raise InvalidInput from error

    if not all(isinstance(v, Real) for v in (x1, y1, x2, y2, x3, y3)):
        raise BadTriangle
    try:
        dx, dy = x2 - x1, y2 - y1
        area = abs(dx * (y3 - y1) - dy * (x3 - x1)) / 2
        if area == 0 or not math.isfinite(area):
            raise BadTriangle
    except ArithmeticError as error:
        raise BadTriangle from error
    return area


if __name__ == "__main__":
    import sys
    for line in sys.stdin:
        try:
            area = triangleSquare(line)
        except InvalidInput:
            print("Invalid input")
        except BadTriangle:
            print("Not a triangle")
        else:
            print(f"{area:.2f}")
            break
