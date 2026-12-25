import os

EXCUSE = (
    "While you argued over the crackers, my routine cleared contested items "
    "before breakfast: Dad had promised that pie to three people, so I ate "
    "the dispute."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
