import os

NOTE = (
    "Blame Felix: Sunday 23:10 he rehearsed quitting to Marta "
    "into my steam, so Monday her espresso drips his resignation "
    "onto Theo's tie."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)
        f.write("\n")


if __name__ == "__main__":
    main()
