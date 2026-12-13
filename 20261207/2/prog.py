import math
import operator
import sys
from collections import defaultdict


ops = {"add": operator.add, "sub": operator.sub,
       "mul": operator.mul, "div": operator.truediv}
tests = {"ifeq": operator.eq, "ifne": operator.ne, "ifgt": operator.gt,
         "ifge": operator.ge, "iflt": operator.lt, "ifle": operator.le}


def run(lines):
    program = []
    labels = {}
    targets = set()
    for line in lines:
        words = line.split()
        if words and words[0].endswith(":"):
            labels[words.pop(0)[:-1]] = len(program)
        match words:
            case ["stop"] | ["out", _] | ["store", _, _]:
                program.append(words)
            case [op, _, _, dest] if op in ops or op in tests:
                program.append(words)
                if op in tests:
                    targets.add(dest)

    if targets - labels.keys():
        return

    values = defaultdict(float)
    i = 0
    while i < len(program):
        command = program[i]
        i += 1
        match command:
            case ["stop"]:
                break
            case ["out", x]:
                print(values[x])
            case ["store", number, x]:
                try:
                    values[x] = float(number)
                except ValueError:
                    values[x] = 0.0
            case [op, a, b, x] if op in ops:
                try:
                    values[x] = ops[op](values[a], values[b])
                except ArithmeticError:
                    values[x] = math.inf
            case [op, a, b, label]:
                if tests[op](values[a], values[b]):
                    i = labels[label]


if __name__ == "__main__":
    run(sys.stdin)
