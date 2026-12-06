import struct
import sys


header = struct.Struct("<4sI4s4sIHHIIHH4sI")
data = sys.stdin.buffer.read(header.size)
if len(data) < header.size:
    print("NO")
else:
    riff, size, wave, fmt, _, kind, channels, rate, _, _, bits, marker, length = header.unpack(data)
    if (riff, wave, fmt, marker) == (b"RIFF", b"WAVE", b"fmt ", b"data"):
        print(f"Size={size}, Type={kind}, Channels={channels}, Rate={rate}, "
              f"Bits={bits}, Data size={length}")
    else:
        print("NO")
