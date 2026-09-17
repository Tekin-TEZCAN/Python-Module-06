from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frog", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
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
