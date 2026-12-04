"""Bitcoin Price Call: One Number, One Case.

A deterministic, standard-library-only program that writes a
280-character BTC/USD forecast for 21:00 WIB (14:00 UTC) on 5 Dec
2026 to /output/entry.txt.

The forecast is fixed text: no input, no network, no randomness, so
the same bytes are produced on every run. The number is grounded in
prices actually observed on 4 Dec 2026: BTC near $51,500 after
crashing to a $50,855 low on 3 Dec (lowest since August 2024, RSI
18, extreme fear 6/100) on NSA quantum-encryption warnings, with the
prediction-market median for 5 Dec at $51,840. The call is a modest
oversold drift back to $52,000 — the fear is overblown because BTC's
signatures are not directly affected, the $50,855 low held twice,
but $53k caps the bounce — and it names the level that kills it:
a break of $50,000 opens $44,000. The forecast measures 250
characters, inside the gate's 1-280 window.
"""

import os

# The forecast: one definite number ($52,000), a timestamp (21:00
# WIB, 5 Dec), reasoning tied to real levels ($50,855 low, RSI 18,
# $53k resistance, $51,840 market median), and a risk line (a break
# of $50,000 opens $44,000). 1-280 characters per the gate.
CALL = (
    "BTC $52,000 at 21:00 WIB, 5 Dec: the $50,855 low held twice, "
    "the quantum scare is overblown \u2014 BTC's signatures aren't "
    "directly affected \u2014 and RSI 18 says oversold, so price "
    "drifts to $52k under $53k resistance. Wrong if $50,000 breaks: "
    "$44,000 opens."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = CALL
    assert 1 <= len(text) <= 280, f"call is {len(text)} chars"
    assert text.strip(), "call must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
