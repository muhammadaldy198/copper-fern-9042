import os

NOTE = (
    "Blame Felix: Sunday 21:40 he developed film in my tank, "
    "so Monday Marta's espresso drips out slow, printing her "
    "shocked face in the crema for Theo."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)
        f.write("\n")


if __name__ == "__main__":
    main()
