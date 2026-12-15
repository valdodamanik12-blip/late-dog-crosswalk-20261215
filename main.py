import os

LINE = (
    "Sorry I'm late: I got stuck behind a man teaching his dog to use "
    "the crosswalk, and the dog kept stopping to raise its paw with questions."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
