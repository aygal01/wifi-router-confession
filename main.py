"""Your Wi-Fi router finally confesses, in one line."""

import os

LINE = (
    "I die at the reveal because after 214 movie nights of you "
    "pausing to ask who that guy is, I wanted one ending you "
    "couldn't pause."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
