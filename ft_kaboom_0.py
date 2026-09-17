import alchemy.grimoire


def main() -> None:
    print(
        "=== Kaboom 0 ===\n"
        "Using grimoire module directly\n"
        "Testing record light spell: "
        f"{alchemy.grimoire.light_spell_record('Fantasy', 'Earth,wind,fire')}"
    )


if __name__ == "__main__":
    main()
