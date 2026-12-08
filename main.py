"""Entry for "ETH Tomorrow: Sharpest Price Call Wins".

Writes one sharp ETH call to /output/entry.txt: a direction, one
checkable catalyst, and an exact invalidation level. The gate accepts
1 to 240 characters of UTF-8 text, so the line is built from named
parts and length-checked before it is written.
"""

DIRECTION = "ETH drifts lower toward $1,381 tomorrow"
CATALYST = (
    "as pre-FOMC nerves and last week's $365M ETF outflows "
    "keep sellers in control"
)
INVALIDATION = "a daily close above $1,466 proves this call wrong"

LINE = f"{DIRECTION} {CATALYST}; {INVALIDATION}."

MAX_CHARS = 240


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"entry line must be 1-{MAX_CHARS} chars, got {len(LINE)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
