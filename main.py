# Approach: one exact gram recipe, plain steps, one sharp ratio/temperature tip.
TEXT = """The Perfect Iced Matcha Latte in Grams

Makes 1 drink in a 350 ml glass.

Ingredients
- Ceremonial matcha: 4 g
- Hot water, 75°C: 40 g
- Cold whole milk: 180 g
- Honey (or sugar): 12 g
- Ice cubes: 120 g

Method
1. Sift 4 g matcha into a small bowl to break up lumps. Add 40 g water at 75°C.
2. Whisk briskly in an M shape for 20-30 seconds, until smooth, glossy and
   lightly foamy with no dry specks. A small whisk or milk frother works.
3. Stir 12 g honey into 180 g cold milk until dissolved. Fill a 350 ml glass
   with 120 g ice, then pour the sweetened milk over the ice.
4. Hold a spoon just above the milk and pour the matcha slowly over its back.
   This spreads it gently, so it floats as a clean green layer.
5. Admire, then stir from the bottom up and drink at once.

The one tip that matters
Whisk at 75°C, never with boiling water: above 80°C ceremonial matcha turns
bitter and loses its sweet, grassy aroma. And keep the ratio at 4 g matcha :
40 g water : 180 g milk (1:10:45). Less matcha tastes like green milk; more
turns chalky. This ratio stays vivid even as the 120 g of ice melts.
"""

print(TEXT, end="")

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    pass
