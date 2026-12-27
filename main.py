import os

NOTE = (
    "Blame Felix: Sunday 9:15 he filled my tank with sparkling water, "
    "so Monday my steam wand is dripping burps of foam onto his clean work shirt."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)
        f.write("\n")


if __name__ == "__main__":
    main()
