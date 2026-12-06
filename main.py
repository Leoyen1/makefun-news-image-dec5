"""Copy the bundled entry.png to the output path.

The image is rendered at build time and shipped in this repository;
this program only copies it, so both runs produce identical bytes.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def resolve_out_dir():
    """Honour $MAKEFUN_OUTPUT_DIR when set and non-empty, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return out_dir


def main():
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    # Binary copy, chunked, so the output is byte-identical every run.
    with open(SOURCE, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst, length=1024 * 64)
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        raise RuntimeError("copied entry.png has the wrong size")
    print("wrote " + dest)


if __name__ == "__main__":
    main()
