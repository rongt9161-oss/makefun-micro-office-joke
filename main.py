import os

LINE = "My inbox had 4,096 unread emails, so I did what any professional would do: marked them all as read and felt absolutely nothing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
