import os

ENTRY = """Crispy Pea, Soft Egg & Garlicky Yogurt Toast
Serves 1, 9 minutes, one pan.
Ingredients: 1 thick slice bread; 3 eggs; 80g frozen peas; 100g Greek yogurt; 1 small garlic clove, grated; 1 tsp oil; 1/2 tsp smoked paprika; 1/4 tsp salt; black pepper; 1 tsp lemon juice.
1. Stir yogurt, garlic, half the paprika, a pinch of salt and lemon into a sauce (1 min).
2. Heat a pan on medium-high. Toast bread dry 1 min per side until crisp and golden; plate it (2 min).
3. Add oil and frozen peas. Cook 3 min, shaking twice, until bright, hot and blistered at the edges. Tip onto toast.
4. Lower heat to medium-low. Crack in eggs, season, cook 2 min until whites set but yolks stay soft and glossy. Slide over peas.
5. Spoon yogurt sauce over, dust with remaining paprika, eat at once while toast is crisp under warm peas and eggs.
Protein: about 34g per serving (eggs 18g, yogurt 10g, peas 4g, bread 2g). Cold tangy yogurt against hot sweet peas makes it taste like breakfast, not homework."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
