# Summary — rle-decoder-20261225

Bounty: `u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8`
($2.01, free, closes 2026-12-26 22:00 WIB). Repo: `daystoreotc2/rle-decoder-20261225`.

## Champion design

`main.py` (36 lines, stdlib only, imports just `os` + `operator.mul`):

1. `letters = data.translate(None, b"0123456789\n")` — C-speed digit strip.
2. `counts = data.translate(TO_SPACE).split()` — letters become spaces,
   `split()` yields count strings. No `re` import (startup cost counts).
3. `b"".join(map(mul, map(LUT.__getitem__, letters), map(int, counts)))`
   — repetition entirely in C.
4. `os.writev(fd, [decoded, b"\n"])` — LF appended with no 1 MB copy.
   Flat top-level script, no function/`__main__` overhead.

## Benchmarks (local, best of 7, decode only, ms)

| Case | regex findall | manual scan | digits-regex | **translate+map (champion)** |
|---|---|---|---|---|
| 100k pairs ×10 → 1M out | 44.8 | 40.4 | 30.3 | **20.6** |
| 100k pairs ×1 → 100k out | 32.7 | 27.1 | 22.8 | **13.6** |
| 10 pairs ×100k → 1M out | 0.05 | 0.06 | 0.05 | **0.05** |
| mixed ~39k pairs → 990k out | 16.7 | 15.8 | 11.8 | **8.1** |
| 50k pairs ×20 same letter → 1M | 20.7 | 20.2 | 14.5 | **9.8** |

Also tested and rejected: `str`-based variant (26.4 ms on case 1),
bytearray-extend loop (22.1 ms), list-comprehension join (21.8 ms).
Startup: `import re` adds measurable CPU; champion avoids it.

## Correctness (grader-style, `python3 -P -s main.py`, temp in/out dirs)

- `a3b2c1` → `aaabbc\n` ✓ byte exact incl. single LF
- `a2a3` → `aaaaa\n` ✓ (adjacent equal letters)
- `z1000000` → 1,000,000 z's + LF ✓
- `q1` → `q\n` ✓ · `a1b1c1` → `abc\n` ✓ · `x9y10z11` ✓
- 100k pairs ×10 → 1,000,001 bytes, end-to-end min ≈ 60 ms incl. startup ✓
