import os

LINE = "My alarm watched me hug the snooze button like a teddy bear at 6:59, declared me legally a blanket burrito, and went back to sleep out of professional respect."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
