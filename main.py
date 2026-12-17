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
    data = source.read_bytes()
    # Guard the gate spec locally: a whole PNG, at most 1 MiB.
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png is not a PNG")
    if len(data) > 1_048_576:
        raise ValueError("entry.png exceeds 1 MiB")
    output = Path("/output/entry.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)


if __name__ == "__main__":
    main()
