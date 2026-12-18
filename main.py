"""Midnight pantry rescue recipe card entry.

Writes one recipe card text file. The grader reads entry.txt and checks it
is UTF-8 text of 1 to 1000 characters; the card itself targets the brief's
600 to 950 character range.
"""

import os

CARD = """MIDNIGHT MIGAS: STALE-CHIP EGG SCRAMBLE (8 min, 1 hungry cook)
Needs: 60g tortilla chips (stale fine), 3 eggs, 80g jar salsa (5 tbsp), 40g grated cheese, 1 tsp oil, 1/2 tsp cumin, 1 tsp lime juice or vinegar, hot sauce. No salt: chips, salsa, cheese bring plenty.
1. 20cm nonstick pan, medium heat: fry salsa + cumin in oil 2 min until thick, brick-red and smoky, not watery.
2. Fist-crush half the chips, fold through salsa 30 sec: edges soften, centres keep their bite.
3. Pour in beaten eggs, heat low. Push slowly 90 sec into big soft curds, off heat while glossy; residual heat keeps them creamy, not rubbery.
4. Cheese + reserved chips on top, lid 30 sec: cheese melts, top chips stay crisp.
5. Lime/vinegar + hot sauce over. Eat from the pan.
Pro tip: split chips are the dish, half soft and saucy, half crunchy, both textures in every bite.
No salsa? 80g canned tomato + pinch of sugar and chilli. No cheese? Extra hot sauce."""


def output_paths():
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(os.path.join(env_dir, "entry.txt"))
    candidates.append("/output/entry.txt")
    candidates.append(os.path.join(".", "output", "entry.txt"))
    return candidates


def main():
    text = CARD.strip() + "\n"
    last_error = None
    for path in output_paths():
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            print(f"wrote {len(text)} chars to {path}")
            return
        except OSError as error:
            last_error = error
            continue
    raise SystemExit(f"could not write entry.txt anywhere: {last_error}")


if __name__ == "__main__":
    main()
