import os

# One dawn scene, ending on the people who share it.

LINE = (
    "Book Indonesia for 5:12 a.m. on Ijen, when blue flames crawl over sulfur "
    "and miners pass with 70-kilo baskets; by sunrise, you're sharing nasi "
    "campur with them—family."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
