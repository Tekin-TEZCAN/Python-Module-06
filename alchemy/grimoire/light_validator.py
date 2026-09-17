from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    ingredients_list = ingredients.split(",")
    for i in ingredients_list:
        if i.lower() in light_spell_allowed_ingredients():
            return "VALID"
    else:
        return "INVALID"
