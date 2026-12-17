"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps (255 characters, under the 280 cap)
to /output/entry.txt. Deterministic, standard library only, no network.
The steps were chosen by a local pairwise tournament of variants scored
against the published judge criteria: practical with tools at hand,
fluffy texture, burnt smell cut, char kept out, short and clear.
"""

from pathlib import Path

ENTRY = (
    "1. Off the heat, lift the lid to vent smoke; never stir, "
    "or char flavours every grain.\n"
    "2. Spoon the pale top loosely into a warm bowl, "
    "stopping well above the scorch.\n"
    "3. Cover with a damp towel 5 minutes to absorb burnt smell "
    "and steam, then fluff gently."
)


def validate(entry: str) -> None:
    # Explicit checks, not assert: `python3 -O` strips asserts, and a
    # malformed entry should fail loudly instead of being graded.
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    lines = entry.split("\n")
    if len(lines) != 3:
        raise ValueError(f"entry must be exactly three steps, got {len(lines)}")
    for number, line in enumerate(lines, start=1):
        if not line.startswith(f"{number}. ") or not line[3:].strip():
            raise ValueError(f"step {number} is missing or unnumbered: {line!r}")
        if line != line.strip():
            raise ValueError(f"step {number} has stray surrounding whitespace")


def main() -> None:
    validate(ENTRY)
    out_dir = Path("/output") if Path("/output").is_dir() else Path("output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write beside the target, then rename over it: a crash mid-write
    # leaves the previous entry.txt intact instead of a truncated file.
    tmp = out_dir / "entry.txt.tmp"
    tmp.write_text(ENTRY, encoding="utf-8")
    tmp.replace(out_dir / "entry.txt")


if __name__ == "__main__":
    main()
