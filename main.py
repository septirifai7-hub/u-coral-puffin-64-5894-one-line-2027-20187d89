# One Line, 2027: bold first, then wit and punch.
# An AI treasury, gold as nostalgia, and Bitcoin demoted to a
# checking account — one specific, repeatable sentence.

import os
import pathlib

LINE = (
    "In 2027 an AI agent will hold a treasury bigger than half the "
    "S&P 500, buy gold for nostalgia, and call $175,000 Bitcoin its "
    "checking account."
)


def emit() -> None:
    assert LINE.strip()
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 200
    # A single sentence: one full stop, at the very end.
    assert LINE.endswith(".") and LINE.count(".") == 1
    directory = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    emit()
