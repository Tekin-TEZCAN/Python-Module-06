from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    ingredients_list = ingredients.split(",")
    for i in ingredients_list:
        if i.lower() in dark_spell_allowed_ingredients():
            return "VALID"
    else:
        return "INVALID"
