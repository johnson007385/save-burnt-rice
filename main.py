"""Save the Burnt Rice: a three-step kitchen rescue.

Writes exactly three short steps (255 characters, under the 280 cap)
to /output/entry.txt. Deterministic, standard library only, no network.
The steps were chosen by a local pairwise tournament of variants scored
against the published judge criteria: practical with tools at hand,
fluffy texture, burnt smell cut, char kept out, short and clear.
"""

import os

ENTRY = (
    "1. Off the heat, lift the lid to vent smoke; never stir, "
    "or char flavours every grain.\n"
    "2. Spoon the pale top loosely into a warm bowl, "
    "stopping well above the scorch.\n"
    "3. Cover with a damp towel 5 minutes to absorb burnt smell "
    "and steam, then fluff gently."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert ENTRY.count("\n") == 2  # exactly three steps
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
