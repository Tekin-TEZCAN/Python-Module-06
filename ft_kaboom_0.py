import alchemy.grimoire


def main() -> None:
    
    print("=== Kaboom 0 ===\n"
          "Using grimoire module directly\n"
          f"Testing record light spell: {alchemy.grimoire.light_spell_record('Fantasy','Earth,wind,fire')}")


if __name__ == "__main__":
    main()