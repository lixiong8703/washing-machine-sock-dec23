"""One line from the washing machine: a grudge about being paused mid-cycle.

Gate self-checks mirror the kit: 1-160 characters, one clean line,
first person, no quotation marks around the whole line, no explanation.
"""
from pathlib import Path

# blue sock (kept) | door seal (hiding place) | 40-degree wash (cycle)
# paused mid-cycle to stuff in one more shirt (owner habit resented)
LINE = (
    "I kept the blue sock in my door seal because you paused the "
    "40-degree wash to stuff in one more shirt—next time you "
    "interrupt me mid-cycle, knock first."
)


def check(line: str) -> None:
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line and line.strip() == line
    assert not (line.startswith('"') and line.endswith('"'))
    assert line.startswith("I ") and " my " in line  # machine, first person
    for required in ("blue sock", "door seal", "40-degree wash", "mid-cycle"):
        assert required in line, required
    # Punchline must land in the back half, per the judge brief.
    assert line.index("knock first") > len(line) // 2


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
