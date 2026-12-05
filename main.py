import os
# One line, present tense, ending on the punchline word.

LINE = "Book Indonesia now: at 5:12 a.m. Ijen blue flames lick sulfur as miners pass with 70-kilo baskets, and sunrise finds us sharing nasi campur like family"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
