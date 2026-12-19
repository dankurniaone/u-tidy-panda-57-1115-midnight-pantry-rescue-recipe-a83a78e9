import os

CARD = """LEMON TUNA-PEA PASTA, CRISPY CRUMBS
Serves 1, 12 minutes.

INGREDIENTS: 100g spaghetti; 80g tuna in oil, oil reserved; 80g frozen peas; 25g panko; 1 garlic clove, sliced; 1/2 tsp chilli flakes; 1/2 lemon, zest and juice; 120ml pasta water.

1. Boil pasta in salted water to 1 minute shy of packet time; peas in for the last 2 minutes. Reserve water, drain.
2. Meanwhile toast panko in half the tuna oil, medium heat, 2-3 minutes until deep golden. Set aside.
3. Warm remaining oil; garlic and chilli, 30 seconds, fragrant not brown.
4. Add pasta, peas, tuna in big flakes, 80ml pasta water. Toss hard 1 minute until glossy; splash more if dry.
5. Off heat, lemon zest and juice in. Toss, bowl, crumbs on top.

PRO TIP: Crumbs last, lemon off heat. Crunch and brightness survive; starchy water makes it silky, no cream.
"""

paths = []
output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if output_dir:
    paths.append(os.path.join(output_dir, "entry.txt"))
paths.extend(("/output/entry.txt", "output/entry.txt", "entry.txt"))

for path in paths:
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(CARD)
    except OSError:
        pass

print(CARD)
