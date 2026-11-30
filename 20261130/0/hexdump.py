import sys



with open(sys.argv[1], "rb") as file:
    offset = 0
    while c := file.read(16):
        print(f"{offset:08x}: {c.hex(' ')}")
        offset += len(c)
