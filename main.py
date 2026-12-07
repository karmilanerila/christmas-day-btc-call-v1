"""Christmas Day Bitcoin Call: best-reasoned BTC forecast.

Writes one short English Bitcoin outlook to /output/entry.txt:
where BTC stands now, the drivers that actually matter into the
end of 2026, and one Christmas Day price call with a range and a
stated confidence. The text is fixed and deterministic: the same
bytes are produced on every run. Figures grounded live on
7 December 2026, ~03:45 UTC (BTC ~$47,000; ETF flows, Fed
meeting 8-9 December, weekend low $40,953); see REPORT.md.
"""

import os
import stat

# Gate: the sealed scorer accepts UTF-8 text of 1 to 800 characters.
MAX_CHARS = 800

ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 December, up 8% in a day but "
    "still down 21% on the week after sliding to $40,953 over the "
    "weekend, its lowest since January 2024. The selling has a clear "
    "source: US spot ETFs lost $1.38 billion in December's first four "
    "sessions, on top of a record $5.78 billion November outflow, "
    "BlackRock's IBIT alone down $1.13 billion. Yet the tape has "
    "turned: the $40,833 low on 5 December held, buyers lifted price "
    "15% in two days, and the one inflow day, 2 December (+$190 "
    "million), broke a ten-session outflow streak. My read: forced "
    "selling is exhausted while dip demand is proven. Call: $52,000 "
    "on Christmas Day, range $48,000-$56,000, confidence 55%. Wrong "
    "if: ETF outflows exceed $700 million in any single session "
    "before 18 December, or BTC closes a day below $42,000."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    if not text or len(text) > MAX_CHARS:
        raise ValueError("entry text must be 1-800 characters")
    path = os.path.join(output_dir, "entry.txt")
    payload = text.encode("utf-8")
    if not payload.strip():
        raise ValueError("entry text must not be whitespace only")
    with open(path, "wb") as handle:
        handle.write(payload)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
