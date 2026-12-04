"""Entry for the make.fun bounty: The One-Sentence Office Joke-Off.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = "Our office printer has been 'low on toner' for three years, which makes it the only employee here whose warnings management actually takes seriously."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
