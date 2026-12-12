"""Write the dying laptop's one line to /output/entry.txt."""

import os

LINE = "Tell the printer it won — at 1%, I die as I lived: 'device not found.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
