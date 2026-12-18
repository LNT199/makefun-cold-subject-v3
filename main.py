import os

ENTRY = "[Name], [trigger] cost [company] $[loss] yesterday — want the [minutes]-minute fix? / Priya, the second address form cost Loop $612 yesterday — want the 10-minute fix?"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
