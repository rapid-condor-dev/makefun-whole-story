"""make.fun entry: One Line, One Whole Story.

Writes one line holding a complete tiny story to /output/entry.txt.
Gate: 1-240 chars, one line.

The judge looks for a character, a turn and an ending that lands, so
the line gives the keeper thirty years of one-way letters, then turns
on the single bottle that comes back - and ends on her words, not his.
The ring proves it is her; the note is the ending.
"""

import os

LINE = "For thirty years, the lighthouse keeper cast a bottled letter to the wife who had left him; the year one washed back, it held her ring and a note: 'Your light found me. Come home.'"

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 240, f"entry length {len(LINE)} out of range 1-240"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
