"""Write the one-line 3-ingredient recipe entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sear 400g mushrooms in a smoking dry pan, untouched 4 min; "
    "add 40g butter and 2 smashed garlic cloves, baste to mahogany"
    "\u2014meaty, glossy, steakhouse-rich."
)


def main() -> None:
    input_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR", "/input"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    _ = input_dir  # This entry needs no input files.
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
