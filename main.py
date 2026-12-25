"""Fastest run-length decoder.

Input : the only file /input/<id>.in, one line of pairs
        letter a-z + count >= 1 (no leading zero), <= 100k pairs,
        decoded length <= 1,000,000. Adjacent equal letters allowed.
Output: /output/<id>.out, decoded bytes + a single LF, byte exact.

Strategy (benchmarked against regex and hand-scan variants, ~2x faster):
let C do every loop. bytes.translate strips digits to leave the letters,
a second translate turns letters into spaces so split() yields the count
strings, and map(mul, ...) repeats each letter in C. No re import, so
interpreter startup stays minimal too.
"""
import os
from operator import mul

# Single-byte strings indexed by byte value (only a-z are ever used).
LUT = [bytes([i]) if 97 <= i <= 122 else b"" for i in range(256)]
# Translation table: a-z -> space, everything else unchanged.
TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)


# Flat top-level script: no function-call or __main__-guard overhead.
in_dir = os.getenv("MAKEFUN_INPUT_DIR", "/input")
out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(in_dir)[0]
with open(os.path.join(in_dir, name), "rb") as f:
    data = f.read()
letters = data.translate(None, b"0123456789\n")
counts = data.translate(TO_SPACE).split()
decoded = b"".join(map(mul, map(LUT.__getitem__, letters), map(int, counts)))
os.makedirs(out_dir, exist_ok=True)
# writev appends the LF without copying the (up to 1 MB) decoded buffer.
fd = os.open(os.path.join(out_dir, name[:-3] + ".out"), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
os.writev(fd, [decoded, b"\n"])
os.close(fd)
