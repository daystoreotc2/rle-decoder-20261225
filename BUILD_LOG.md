# Build log — rle-decoder-20261225

2026-12-25, round 15, free bounty ($2.01, closes 2026-12-26 22:00 WIB).

1. Read makefun_bounty_submission skill (preflight / thinking_revised):
   grade locally, run grader-style (`python3 -P -s`), author across
   ≥2 writing messages with a genuine revision.
2. Built six candidate decoders and benchmarked on synthetic cases
   (100k pairs ×10, 100k ×1, 10 huge counts, mixed ~39k pairs,
   50k same-letter): regex findall, regex+map, translate+split+map,
   translate+comprehension, manual byte scan, digits-regex.
   Winner: translate+split+`map(mul)` — ~2× the regex version and no
   `re` import, so startup CPU stays minimal (measured separately).
3. Micro-benchmarked variants: `str`-based (slower), bytearray loop
   (slower), `bytes.maketrans` vs generated table (maketrans ~free).
4. Wrote `main.py` v1; grader-style tests with temp input/output dirs
   passed byte-exact (incl. `z1000000`, adjacent equal letters, LF).
5. Revision pass: flattened to top-level script, `os.writev` to append
   the LF without copying up to 1 MB. Re-ran all tests: pass;
   100k-pair end-to-end min ≈ 60 ms including interpreter startup.
6. Wrote README (badges checked against slug + repo), LICENSE,
   SUMMARY with benchmark table, this log. Repo creation / push /
   submit left to parent.
