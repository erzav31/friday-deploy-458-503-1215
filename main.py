import os

ENTRY = "I deployed at 4:58 p.m. Friday to save my weekend, and by 5:03 my weekend had been promoted to on-call with catering."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
