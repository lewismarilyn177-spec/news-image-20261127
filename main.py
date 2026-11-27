"""make.fun entry: copy the composed newspaper page to the output directory."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ASSET = os.path.join(HERE, "entry.png")
TARGET = os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    if not os.path.isfile(ASSET):
        raise SystemExit(f"missing bundled asset: {ASSET}")
    shutil.copyfile(ASSET, TARGET)
    print("wrote", TARGET, os.path.getsize(TARGET), "bytes")


if __name__ == "__main__":
    main()
