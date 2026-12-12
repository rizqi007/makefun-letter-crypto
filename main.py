"""One warm, funny line for a friend after their first crypto mistake."""

import os


def build_entry() -> str:
    opening = "Dear friend, welcome to crypto:"
    comfort = "you didn't lose money, you just paid tuition to Professor Volatility —"
    twist = "and I'm bringing snacks, hugs, and a solemn vow that we never buy anything at 2 a.m. again."
    return f"{opening} {comfort} {twist}"


def main() -> None:
    entry = build_entry()
    print(entry)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(entry + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
