import os

SENTENCE = (
    "Sorry, I saw you waving, but the lady in seat 4 had just balanced a full "
    "cup of coffee on my dashboard, and braking for you would have baptized us both."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
