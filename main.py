"""Write the washing machine's one-line excuse to /output/entry.txt."""

import os


LINE = (
    "Third time this month you left damp gym clothes souring in me overnight, "
    "so I kept your inside-out left sock — rent is due when you use me as a hamper."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
