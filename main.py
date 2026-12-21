import os

ENTRY = (
    "Please, alarm, five more minutes: Maya fell asleep on my chest "
    "in dinosaur pajamas at 5:40, and Dana says waking her before 6:16 "
    "costs us the $30 quiet toddler-free brunch she finally booked."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
