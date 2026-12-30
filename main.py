"""Make.fun bounty entry: a one-sentence excuse program spoken by the bus
itself, celebrating three green lights on Maple."""

import os

ENTRY = "I saw your wave, but I had just hit all three green lights on Maple and wanted to see how far this new personality would take me."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
