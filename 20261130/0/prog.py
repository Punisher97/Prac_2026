import pickle
import random
import struct


class SerCls:
    def __init__(self):
        self.lst = [1, 2, 3]
        self.dct = {"a": 1, "b": 2}
        self.num = 10
        self.st = "hello"


ser = SerCls()
data = pickle.dumps(ser, protocol=0)
del ser

ser1 = pickle.loads(data)
print(ser1.lst, ser1.dct, ser1.num, ser1.st)


del ser1
del SerCls

try:
    pickle.loads(data)
except AttributeError:
    print("Класс SerCls удалён")

class SerCls:
    def __init__(self):
        self.lst = [1, 2, 3]
        self.dct = {"a": 1, "b": 2}
        self.num = 10
        self.st = "hello"


ser1 = pickle.loads(data)
print(ser1.lst, ser1.dct, ser1.num, ser1.st)


del SerCls


class SerCls:
    pass


ser1 = pickle.loads(data)
print(ser1.lst, ser1.dct, ser1.num, ser1.st)


items = [
    (random.random(), bytes(random.sample(range(5), 3)), random.randrange(10000))
    for _ in range(10)
]

with open("data.bin", "wb") as file:
    for number, chars, integer in items:
        file.write(struct.pack("f3si", number, chars, integer))

size = struct.calcsize("f3si")
with open("data.bin", "rb") as source, open("network.bin", "wb") as target:
    while True:
        record = source.read(size)
        if not record:
            break
        number, chars, integer = struct.unpack("f3si", record)
        target.write(struct.pack("!f3si", number, chars, integer))
