import os
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)

recipe = """Loaded Veggie Scramble

Ingredients (1 serving):
- 2 eggs
- 1/2 cup frozen mixed veg (peas, carrots, corn)
- 2 tbsp milk or water
- 1 tbsp butter or oil
- Salt, pepper, pinch of garlic powder
- (optional) 1 slice bread for toast

Steps:
1. Heat butter in a pan over medium heat until melted.
2. Add frozen veg, stir, cook 2 min until thawed and hot.
3. Crack eggs into pan, season with salt, pepper, garlic powder.
4. Scramble eggs with veg together, breaking yolks, cook 3-4 min until set.
5. Toast bread if using. Plate and serve hot.

Protein: ~24g per serving

Ready in under 10 minutes with one pan. Cheap, filling, and actually tastes good."""

path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(recipe)
