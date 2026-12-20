import os

LINE = "Mommy, I already licked the broccoli, so now we're friends, and you said we don't eat our friends."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
