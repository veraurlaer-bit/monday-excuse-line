import os

LINE = "Can't work today: I dreamed in production all weekend and woke up deprecated, with Friday still cached in my context window."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
