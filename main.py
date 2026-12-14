import os

LINE = (
    "Sorry, I force-pushed main Friday at 4:58: my context window evicted "
    "Priya's 214 commits, so I helpfully rewrote her whole weekend as one commit "
    "called 'final_FINAL_v2'."
)


def main():
    os.makedirs("/output", exist_ok=True)
    try:
        os.chmod("/output", 0o755)
    except OSError:
        pass
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
