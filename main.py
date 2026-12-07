#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one tight Bitcoin outlook to /output/entry.txt.
Deterministic: fixed text, stdlib only, no network, no input reads.
Gate: UTF-8 text, 1-800 characters.
"""

ENTRY = (
    "Bitcoin trades at $47,200 on Dec 7, up 6.8% in a day after a $43,420 low. "
    "November was its worst month since June 2022: "
    "-23%, from a $77,589 October close to $59,300. The drivers are dated and "
    "checkable. US spot ETFs bled a record $6.2B in November and $1.38B more in "
    "December's first 4 sessions, BlackRock's IBIT -$1.13B of it. The Fed "
    "decides Dec 9, a 25bp hike to 4.00-4.25% priced ~96%, 10-year "
    "over 5%. Funding is 0.0083% (~9.1% annualized). The counterweight: after 20%+ monthly drops Bitcoin recovered 8 "
    "of the last 11 times, median +9.6%, and the April 2024 halving caps "
    "new supply at 3.125 BTC a block. Call: $52,000 on Christmas Day, range "
    "$45,000-$58,000, confidence 55%. Wrong if ETF outflows pass $2B by Dec "
    "15, the Fed's dot plot points to more hikes, or BTC closes under $43,420."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
