import glob
import os
from pathlib import Path

INPUT_DIR = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def sum_even_squares(path):
    data = path.read_bytes()
    total = 0
    for token in data.split():
        if token[-1] & 1:
            continue
        value = int(token)
        total += value * value
    return total


def iter_inputs():
    yield from glob.iglob(str(INPUT_DIR / "*.in"))


def write_result(total, source_name):
    out_name = os.path.basename(source_name)[:-3] + ".out"
    out_path = OUTPUT_DIR / out_name
    out_path.write_text(str(total) + "\n")


def run():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for input_path in iter_inputs():
        write_result(sum_even_squares(Path(input_path)), input_path)


if __name__ == "__main__":
    run()
