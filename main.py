import os

LINE = "hi. i buried your left airpod in the yard. walkies first, then i dig. no police. the right one's insurance."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
