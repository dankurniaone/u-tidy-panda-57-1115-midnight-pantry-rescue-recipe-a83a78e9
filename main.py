#!/usr/bin/env python3
"""Midnight Pantry Rescue recipe card generator.

Writes entry.txt (600-950 characters) to MAKEFUN_OUTPUT_DIR,
or to the current directory when the variable is unset.
"""

import os
from pathlib import Path

ENTRY = """MIDNIGHT PANTRY RESCUE: POTATO-CHIP TORTILLA
Serves 2 | 18 minutes | One 20cm pan

INGREDIENTS
6 large eggs (300g shelled)
150g plain salted potato chips, crushed to 2-3cm shards
80g onion, thinly sliced (or 1 tsp onion powder)
2 tbsp (30ml) olive oil
1/2 tsp smoked paprika
1/2 tsp black pepper
1 tsp lemon juice, plus mayo to serve
No extra salt: the chips season it.

METHOD
1. Whisk eggs, paprika, pepper and lemon. Fold in chips; rest 10 minutes, pressing chips under egg until soft like fried potato.
2. Cook onion in oil over medium heat 4 minutes until sweet, not brown. Pour in egg mixture and level it.
3. Cover, cook on low 5 minutes until edges set and centre still wobbles. Slide onto a plate, flip back into pan, cook 2 minutes.
4. Rest 3 minutes. Cut into wedges; serve warm with mayo.

PRO TIP
Plain or paprika chips only; sour-cream or cheese turn greasy and mask the egg. The 10-minute soak is the whole trick.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {output_path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
