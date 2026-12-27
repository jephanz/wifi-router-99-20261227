import os

LINE = (
    "At 99%, I cut the connection and promoted your download "
    "to a cliffhanger; season two airs when I feel like it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
