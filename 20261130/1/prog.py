import sys


data = sys.stdin.buffer.read()
count = data[0]
tail = data[1:]
size = len(tail)
parts = [tail[i * size // count:(i + 1) * size // count] for i in range(count)]
sys.stdout.buffer.write(data[:1] + b"".join(sorted(parts)))
