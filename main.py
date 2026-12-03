import os

ENTRY = """Crackle-Lace Eggs, Pea-Pop Toast
Serves 1, 10 min, one nonstick pan.
Need: 1 thick slice bread; 3 eggs; 40g grated cheddar; 80g frozen peas; 100g Greek yogurt; butter, lemon juice 1 tsp each; 1/2 garlic clove grated; 1/2 tsp paprika; 1 spring onion sliced; salt 1/4 tsp; pepper 1/8 tsp.
1. Pan on medium. Stir yogurt, garlic, lemon, half the salt, pepper. Keep cold.
2. Toast bread dry, 1 min a side, till crisp; grate cheddar meanwhile. Plate.
3. Melt half the butter; peas in with half the remaining salt, 2 min until bright, blistered. Onto toast.
4. Scatter cheddar thin, toast-size; 90 sec until bubbling slows, edges golden-lacy.
5. Lower heat; crack eggs onto lace, rest of salt, cover (lid/plate) 2 min: whites set, yolks wobble. Spatula-lift onto peas.
6. Melt rest of butter with paprika, 20 sec to brick-red; over yolks. Yogurt beside lace, spring onion over. Eat at once.
Protein: 46g (eggs 18g, yogurt 10g, cheddar 10g, peas 4g, bread 4g). Crackle, sweet peas, runny yolk, cold tang."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
