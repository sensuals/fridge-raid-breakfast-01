import os

ENTRY = """Honey-Heat Snap-Crust Toasts
Serves 1 | 9 min | 1 pan | 48g protein | ~$1.80

Ingredients
- 3 eggs
- 2 bread slices
- 40g cheddar, grated
- 100g Greek yogurt
- 60g frozen peas
- 2 tsp butter
- 1 tsp honey
- 1/2 tsp garlic powder
- 1/2 tsp smoked paprika
- 1/2 tsp chilli flakes
- 1/4 tsp salt, pepper

Min 0-2: Stir yogurt, garlic, salt; chill. Grate cheddar. Heat non-stick pan, medium.
Min 2-5: Scatter cheddar in 2 bread-sized patches; press bread on top. Cook 2-3 min till deep golden, sliding free. Flip 20 sec to crisp; plate cheese-up.
Min 5-7: Melt 1 tsp butter; add peas, cook 1 min till bright, steaming hot. Stir in honey, paprika, chilli 30 sec till glossy; spoon peas over toasts; save glaze.
Min 7-9: Melt rest of butter on med-low; crack in eggs, season. Fry 2 min till whites set, yolks runny (cover 30 sec if tops lag). Slide over peas; glaze yolks; dollop cold yogurt beside each yolk. Eat at once.

Protein: eggs 18g + cheddar 10g + yogurt 10g + bread 7g + peas 3g = 48g."""

def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry must be 1-1000 characters, not only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
