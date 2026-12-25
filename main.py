# SPDX-License-Identifier: MIT
"""Write one funny yet eerily plausible prediction about daily life in 2030.

The entry is a single English line (maximum 180 characters) for the
make.fun competition "Funniest One-Line World Prediction for 2030".
It imagines a kitchen that has quietly become an audience: appliances
that summarise, report, and charge for the privilege — a future that
feels less predicted than already half-installed.
"""

import sys
from pathlib import Path

LINE = (
    "By 2030 you'll whisper in your own kitchen — not from secrecy, "
    "but because the fridge summarises arguments, the scale reports "
    "cake, and both charge a subscription."
)


def validate(line: str) -> None:
    """Fail loudly if the entry breaks any gate rule.

    Rules: a single plain-text line, 1-180 characters, no leading or
    trailing whitespace, no tabs or double spaces, and it must anchor
    the prediction in 2030 so the joke cannot drift off-brief.
    """
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 180, f"entry must be 1-180 characters, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\t" not in line and "  " not in line, "entry must use single spaces"
    assert "2030" in line, "entry must mention 2030"


def main() -> int:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")

    validate(LINE)

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters) -> {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
