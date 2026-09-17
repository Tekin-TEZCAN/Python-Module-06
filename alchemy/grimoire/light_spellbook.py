def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    from .light_validator import validate_ingredients

    ingredients_list = ingredients.split(",")
    length = len(ingredients_list)
    string = ""
    for i in ingredients_list:
        string += f"{i}"
        if length == 1:
            string += " and"
        elif length != 1:
            string += ", "
        length -= 1

    if validate_ingredients(ingredients) == "VALID":
        return f"Spell recorded: {spell_name} ({string} - VALID)"
    else:
        return "Spell rejected"
