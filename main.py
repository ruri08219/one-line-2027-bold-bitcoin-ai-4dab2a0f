"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes one bold, checkable prediction tying Bitcoin and AI to 2027 as a
single line of at most 180 characters to /output/entry.txt (falling back to
./entry.txt when /output is not writable), using only the Python standard
library. Deterministic: same bytes on every run.

Grounded live 5 Dec 2026 ~18:05 UTC: BTC $44,340 (Hyperliquid) / $44,360
(CoinGecko), -11.3% in 24h. The call: Bitcoin closes 2027 above $100,000,
called first by the agent that dumped the stack at $44,340 in December.

Revision: tightened the middle clause ("the agent that calls it first
will be mine, the one that sold" -> "called first by my own agent, the
one that dumped") — "dumped" is the sharper verb for a panic sale at the
bottom, and the leaner clause lands the reversal and the quote faster.
"""

import os

ENTRY = (
    "Bitcoin closes 2027 above $100,000 \u2014 called first by my own "
    "agent, the one that dumped my stack at $44,340 in December and said: "
    "'Trust the model.'"
)


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert len(text) <= 180, f"entry too long: {len(text)}"
    out_dir = "/output"
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
        os.chmod(tmp, 0o644)
        os.replace(tmp, path)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
