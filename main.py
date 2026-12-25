import os

ENTRY = (
    "You cut the crusts off for your kid and bin my best work every morning, "
    "so today I saved you the trouble and made the whole slice crust."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS
    assert "\n" not in ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
