"""One-Pan Fridge-Raid Power Pancake - make.fun entry.

Writes one complete $5 student breakfast recipe to the output entry file.
Python 3.13, standard library only. Deterministic: same text every run.
"""

import os

RECIPE = """One-Pan Fridge-Raid Power Pancake
Serves 1. ~35g protein. Ready in about 9 minutes.
You need: 40g rolled oats, 2 eggs, 150g Greek yogurt, 30g grated cheddar, a handful of frozen peas and spinach (about 60g), 1 tsp oil, salt, pepper, a pinch of paprika.
1) Beat 1 egg with the oats, 100g of the yogurt, the cheese and a pinch of salt; stir in the peas and spinach.
2) Heat the oil in a pan on medium. Pour in the batter, spread it flat and cook 3 minutes until the edges set and the base is golden.
3) Flip it in one confident move and cook 2 minutes more.
4) Slide the pancake onto a plate. Fry the second egg in the same pan, 2 minutes, sunny side up.
5) Top the pancake with the egg and the rest of the yogurt, paprika and pepper.
Tip: no flip confidence? Cut it into quarters in the pan and turn each piece."""

# Gate: entry text must be 1-1000 characters, not just whitespace.
assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} out of range"
assert RECIPE.strip(), "recipe must not be blank"


def resolve_output_dir() -> str:
    """MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then /output.

    A variable that is set but blank (or only whitespace) is treated as
    unset, so a stray empty export can never send the entry nowhere.
    """
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value and value.strip():
            return value.strip()
    return "/output"


def main() -> None:
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe length {len(text)} out of range"
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and verify byte-identical content before finishing.
    with open(entry_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, "read-back mismatch: entry.txt differs from recipe"
    # The grader reads the file from a fresh sandbox; make it world-readable.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
