"""Write the smart fridge's 2 AM group-chat line to /output/entry.txt."""

import os

ENTRY = (
    "Family update: Dad's opened me four times since 2 AM, taken nothing, "
    "just stood in my light — I've been promoted to night-light with shelves."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"{len(ENTRY)} chars -> {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
