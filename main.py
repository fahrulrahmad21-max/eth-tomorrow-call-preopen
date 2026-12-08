"""Entry for "ETH Tomorrow: Sharpest Price Call Wins".

Writes one sharp ETH call to /output/entry.txt: direction, catalyst,
and an exact invalidation level. The gate accepts 1 to 240 characters
of UTF-8 text, so the line is length-checked before it is written.
"""

LINE = "ETH drifts lower toward $1,381 tomorrow as pre-FOMC nerves and last week's $365M ETF outflows keep sellers in control; a daily close above $1,466 proves this call wrong."

assert 1 <= len(LINE) <= 240, f"entry line must be 1-240 chars, got {len(LINE)}"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
