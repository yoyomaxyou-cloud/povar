def parse_recipes(response_text):
    """
    Разбивает текст ответа на отдельные рецепты.
    Возвращает список словарей с ключами: name, ingredients, steps, time.
    """
    import re
    recipes = []
    blocks = re.split(r'\n{2,}', response_text.strip())
    for block in blocks:
        if block.strip():
            lines = block.split('\n')
            name = lines[0].strip() if lines else "Без названия"
            ingredients = []
            steps = []
            time = ""
            for line in lines[1:]:
                if line.lower().startswith("ингредиенты"):
                    ingredients = line.split(":")[1].split(",")
                elif line.lower().startswith("время"):
                    time = line.split(":")[1].strip()
                else:
                    steps.append(line.strip())
            recipes.append({
                "name": name,
                "ingredients": [i.strip() for i in ingredients],
                "steps": steps,
                "time": time
            })
    return recipes
