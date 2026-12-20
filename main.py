import glob
import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def even_square_sum(path):
    total = 0
    with open(path, "rb") as fh:
        tokens = fh.read().split()
    for token in tokens:
        if token[-1] & 1 == 0:
            value = int(token)
            total += value * value
    return total


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for path in glob.glob(os.path.join(INPUT_DIR, "*.in")):
        total = even_square_sum(path)
        name = os.path.basename(path)[:-3] + ".out"
        with open(os.path.join(OUTPUT_DIR, name), "w") as fh:
            fh.write(str(total) + "\n")


if __name__ == "__main__":
    main()
