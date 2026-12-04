import os

ENTRY = """Crackle-Fold Power Toasts
Serves 1 · 9 min · 1 pan · 49g protein

Ingredients
- 3 large eggs
- 2 wholemeal bread slices
- 40g cheddar, grated
- 100g Greek yogurt
- 80g frozen peas
- 2 tsp butter
- 1/2 tsp each garlic powder, smoked paprika
- 1/4 tsp each chilli flakes, salt, pepper

1. Kettle on; cover peas in a mug with boiling water, 2 min. Meanwhile whisk eggs, salt and pepper; stir yogurt, garlic powder, half the paprika; grate cheddar. Drain peas.
2. Melt 1 tsp butter, non-stick pan, medium-high, 30 sec till foaming. Toast bread 1 min a side till golden; plate.
3. Scatter cheddar toast-wide; 45 sec till bubbling, edges golden. Spread yogurt on toast meanwhile. Pour in eggs on low, add peas, leave 30 sec, fold 60 sec to soft ribbons over crisp lace.
4. Push eggs aside; melt rest of butter and paprika 15 sec till brick-red; spoon over. Slide onto toasts, chilli flakes on top, eat at once.

Protein: eggs 18g + cheddar 10g + yogurt 10g + bread 7g + peas 4g = 49g. Crackle, cool tang."""

def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry must be 1-1000 characters, not only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
