import os

CARD = """Midnight Chilli-Peanut Noodles (1 bowl, 10 min)
90g spaghetti or dried noodles, 80g frozen peas
2 tbsp (32g) peanut butter (crunchy if you have it), 1 tbsp soy sauce
2 tsp rice vinegar, 1 tsp sugar, 1 tbsp chilli crisp
1 small garlic clove, grated; spring onion to top (optional)

1. Boil noodles in 1 litre water + 1 tsp salt, 1 min under packet time; peas in for the last 2 min. Save 150ml cooking water, drain.
2. In your eating bowl, whisk peanut butter, soy, vinegar, sugar and garlic with 3 tbsp hot cooking water until pourable.
3. Add noodles and peas. Toss 30 seconds, splashing in cooking water 1 tbsp at a time, until glossy and coated, never soupy.
4. Top with chilli crisp and spring onion. Eat now, while the sauce clings.

Pro tip: Vinegar goes in the bowl, not the pot. Boiled acid turns flat; at the end it stays bright against the peanut butter.
No chilli crisp? Warm 1 tsp chilli flakes in 1 tbsp oil, 20 seconds."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
