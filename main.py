"""One Line: The Christmas Tree's Complaint on Christmas Morning.

Writes the tree's single complaint line to /output/entry.txt.
Deterministic, stdlib only, no network.
"""
import os

LINE = (
    "Since Dec 1 I've held your pickle ornament, blinking lights and a "
    "crooked star over a dry bowl; Christmas morning: somebody water the staff."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
