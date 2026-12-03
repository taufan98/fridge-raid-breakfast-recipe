#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest — make.fun entry.

Writes one complete recipe for a 10-minute, high-protein breakfast a
student can make from a basic fridge. Deterministic, no network, no
randomness, no reads outside this repository.
"""

import os

ENTRY = """ONE-PAN FRIDGE-RAID POWER SCRAMBLE — 10 minutes, ~25g protein, serves 1.

You need: 2 eggs, 1 slice of bread, a handful of frozen mixed veg (about 80g), 20g grated cheese, 2 tbsp Greek yogurt, 1 tsp butter or oil, salt, pepper and a pinch of paprika.

1. Toast the bread. Melt the butter in a pan over medium heat.
2. Tip in the frozen veg and fry 2 minutes until hot and steaming.
3. Beat the eggs with salt and pepper, pour over the veg, scatter the cheese and stir gently for 2 minutes until just set and creamy.
4. Pile the scramble onto the toast, spoon the yogurt on top and dust with paprika.
5. Eat straight away — straight off the board if you are late.

~25g protein per serving. One pan, one plate, no washing-up pile."""


def validate_entry(text: str) -> str:
    """Check the entry text: 1-1000 chars, not only whitespace."""
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 chars, got {len(text)}")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate_entry(ENTRY)

    out_dirs = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dirs.append(env_dir)

    for out_dir in out_dirs:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)


if __name__ == "__main__":
    main()
