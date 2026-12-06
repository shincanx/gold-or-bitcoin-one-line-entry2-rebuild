import os

# One line, max 140 chars: the bounty gate only scores entry.txt of 1-140
# UTF-8 chars, so the text is kept short and the length is asserted.
TEXT = "Gold: central banks bought a record 1,000t and never sell; Bitcoin shed a third in four days. No yield beats no floor."

assert 1 <= len(TEXT) <= 140, "entry must be 1-140 characters"


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
