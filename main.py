import os

NOTE = (
    "Blame Theo: Sunday 10:05 he rinsed paintbrushes in my tank, "
    "so Monday Marta's espresso drips out tie-dye while Felix films "
    "her white blouse turning rainbow."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)
        f.write("\n")


if __name__ == "__main__":
    main()
