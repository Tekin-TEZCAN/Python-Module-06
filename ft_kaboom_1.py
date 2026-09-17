def main() -> None:
    print(
        "=== Kaboom 1 ===\n"
        "Access to alchemy/grimoire/dark_spellbook.py directly\n"
        "Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION"
    )
    from alchemy.grimoire.dark_spellbook import dark_spell_record

    dark_spell_record("Spell_name", "ingredients")


if __name__ == "__main__":
    main()
