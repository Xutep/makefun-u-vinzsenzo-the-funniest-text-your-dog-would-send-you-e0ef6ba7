import os

TEXT = (
    "per my last bark: bowl's been empty 4 minutes, so i've escalated "
    "to doorway staring. also a squirrel is outside committing crimes. "
    "please advise."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
