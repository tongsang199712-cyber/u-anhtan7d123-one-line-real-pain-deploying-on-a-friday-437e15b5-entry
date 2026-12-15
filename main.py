"""One Line, Real Pain: Deploying on a Friday.

Writes a single original funny line (<=140 chars) to /output/entry.txt.

Candidates drafted:
1. "Deployed Friday at 4:59pm: traded my weekend for a pager and a 3am postmortem with cold pizza."
2. "Friday deploy: I bought a weekend and got a pager with a plot twist."
3. "I deployed Friday so Monday-me gets a villain origin story and a 3am page."
First pick: #2, for concision and the bought-a-weekend twist.
Improvement pass: "plot twist" was vague. Reframed as a git-diff stat
("12 files changed, 1 weekend deleted") plus the dread of a typing
indicator from the pager — more concrete, more recognisable to anyone
who has shipped before a weekend, and funnier in fewer words.
"""

from pathlib import Path

LINE = "Friday deploy: 12 files changed, 1 weekend deleted, PagerDuty is typing…"


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"

    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")

    assert target.read_text(encoding="utf-8") == LINE
    print(LINE)


if __name__ == "__main__":
    main()
