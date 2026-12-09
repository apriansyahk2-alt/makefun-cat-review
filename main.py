import os

ENTRY = (
    "Two stars: he works all night to afford the apartment I own, buys toys "
    "I ignore, and still asks permission before sitting on my chair."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
