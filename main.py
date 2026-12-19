import os

LINE = (
    "12:47 a.m. rescue: smear the last tortilla with 1 spoon of peanut "
    "butter and a zigzag of sriracha, line it with 2 chopped pickles and "
    "a fistful of crushed pretzels, roll it tight, and toast it seam-side "
    "down in a dry pan, 40 seconds a side: a warm, crunchy Bangkok street "
    "wrap you eat over the sink in four bites, no plate to wash."
)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
