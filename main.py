"""Write the entry picture: a tiny flour-dusted kitchen robot proudly
hoisting a hilariously lopsided sourdough loaf.

The picture is a square 1024x1024 PNG shipped beside this file; running
this program copies it, byte for byte, to /output/entry.png so every run
is deterministic.
"""

import shutil
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)


if __name__ == "__main__":
    main()
