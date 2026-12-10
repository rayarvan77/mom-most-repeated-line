"""Entry for make.fun: Your Mom's Most Repeated Line.

The program writes one line to /output/entry.txt: the sentence this
writer's mom repeats most often, in the Indonesian she actually says it
in. The detail that makes it hers is the threat at the end of it: come
home late and the door gets locked from the inside. Every phone call
opens the same way, and every kid who grew up with a curfew hears her
voice in it.
"""

from pathlib import Path

# One line, in Mama's own Indonesian: the nightly curfew warning.
ENTRY = "Pulang jam berapa? Jangan malam-malam, nanti Mama kunci pintu dari dalam."


def check_line(text: str) -> None:
    """Guard the kit gate locally: 1-200 chars, one line, not blank."""
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    assert "\n" not in text.strip(), "line must be a single line"
    assert text.strip(), "line must not be blank"


def main() -> None:
    check_line(ENTRY)
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
