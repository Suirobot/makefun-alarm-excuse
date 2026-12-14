import os

LINE = (
    "I rang at 7, you knocked me into the laundry basket, "
    "so I spent the morning beeping at your socks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
