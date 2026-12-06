import sys


text = sys.stdin.buffer.read().decode("utf-8", errors="replace")
original = text.encode("latin1", errors="replace")
restored = original.decode("cp1251", errors="replace").replace("\ufffd", "?")
sys.stdout.buffer.write(restored.encode("utf-8"))
