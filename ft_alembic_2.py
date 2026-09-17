import alchemy.elements


def main() -> None:
    alchemy_element = alchemy.elements
    alchemy_element.create_earth()
    print("=== Alembic 2 ===")
    print("Accessing alchemy/elements.py using'import ...' structure")
    print(f"Testing create_earth: {alchemy_element.create_earth()}")


if __name__ == "__main__":
    main()
