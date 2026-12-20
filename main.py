"""Fridge at 2 AM: the answer has not changed since the last opening."""
import os

# Pickles, expired yogurt, and a decision already regretted.
LINE = ("It's 2 a.m. Stop opening me like the answer changed — pickles, "
        "expired yogurt, and a decision you already regret.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
