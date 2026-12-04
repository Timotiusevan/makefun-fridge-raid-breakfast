import os

ENTRY = """Sunrise Power Scramble on Toast

Ingredients (1 serving):
- 3 eggs
- 80 g frozen peas and spinach
- 100 g Greek yogurt
- 20 g grated cheese
- 1 thick slice of bread
- 1 tsp butter or oil
- Pinch of salt, black pepper and chilli flakes

Steps:
1. Toast the bread and set it aside.
2. Melt the butter in one pan on medium heat. Add the frozen veg and cook 2 minutes, until thawed and hot.
3. Beat the eggs with the salt and pepper. Pour into the pan and stir gently for 2-3 minutes, until just set and glossy.
4. Take the pan off the heat and fold in the cheese until it melts into the eggs.
5. Pile the scramble onto the toast, spoon the yogurt over the top and finish with chilli flakes.

Protein: about 35 g per serving. Ready in 10 minutes, one pan, under $5."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
