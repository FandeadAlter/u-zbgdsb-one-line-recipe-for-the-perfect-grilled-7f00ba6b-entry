"""Parmesan Lace Grilled Cheese — one-line recipe entry.

Technique notes:
- Mayo crust: a thin layer of mayo on the outside of the sourdough
  browns evenly and crisply, more reliably than butter, without
  burning before the centre melts.
- Cheese blend: cheddar brings sharp flavour while mozzarella brings
  the stretch; equal weights keep either from dominating.
- Parmesan lace: parmesan scattered directly in the pan fries into a
  lacy, savoury crust that clings to the sandwich as it cooks.
- Low heat: gentle heat for several minutes per side gives the cheese
  time to fully melt while the crust turns golden, not scorched.
"""

import os
from pathlib import Path

# The complete recipe, as a single line.
ENTRY_TEXT = (
    "Spread 1 tsp mayo outside each of 2 sourdough slices, fill with "
    "30 g each cheddar and mozzarella, scatter 1 tsp parmesan in the "
    "pan, and cook on low heat 4 minutes per side."
)


def validate(text: str) -> None:
    """Validate that the entry is a single line of at most 200 chars."""
    if not text:
        raise ValueError("entry text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if len(text) > 200:
        raise ValueError("entry text must be at most 200 characters")


def main() -> None:
    validate(ENTRY_TEXT)

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    # Write explicit UTF-8 bytes: exact text, no trailing newline, and
    # no platform newline translation can alter the output.
    entry_path.write_bytes(ENTRY_TEXT.encode("utf-8"))
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
