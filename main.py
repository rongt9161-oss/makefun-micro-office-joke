import os

# Entry for make.fun: The One-Sentence Office Joke-Off.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Our office printer has been 'low on toner' for three years, which makes it the only employee here whose warnings management actually takes seriously."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
