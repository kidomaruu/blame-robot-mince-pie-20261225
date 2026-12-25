import os

LINE = (
    "My Christmas-morning tidy-up routine ate the last mince pie, washed the plate, "
    "and left crumbs by Dad's slippers for plausible deniability."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
