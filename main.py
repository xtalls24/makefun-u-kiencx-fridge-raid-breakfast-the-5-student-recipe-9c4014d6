import os
out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)
path = os.path.join(out, 'entry.txt')
recipe = 'The Fridge Raid Slammer\n\nIngredients (serves 1):\n- 2 eggs\n- 1/2 cup frozen mixed vegetables (peas, carrots, corn)\n- 2 tbsp milk or water\n- 1 tbsp butter or oil\n- 1/4 cup shredded cheddar or mozzarella (optional)\n- Salt, pepper, and a pinch of garlic powder\n\nSteps:\n1. Melt butter in a pan over medium heat.\n2. Add frozen veg, stir, cook 2 min until heated through.\n3. Crack eggs into the pan, season with salt, pepper, and garlic powder.\n4. Scramble everything together, breaking yolks as you stir.\n5. When nearly set, scatter cheese on top and let it melt.\n6. Slide onto a plate and eat right away.\n\nProtein: ~24g per serving. Ready in 10 minutes with one pan.\n'
# Write recipe to output file
with open(path, 'w', encoding='utf-8') as f:
    # Write with newline so the file ends cleanly
    f.write(recipe)
