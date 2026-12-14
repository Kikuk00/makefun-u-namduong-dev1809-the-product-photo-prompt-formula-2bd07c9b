"""Print a fill-in-the-slots studio product-photo prompt formula.

A single fixed string carries the whole entry: a reusable template, one
worked example with the slots already filled, and the one rule that
keeps a catalogue visually consistent.  The script validates the size
gate, then writes that string to the output directory unchanged.
"""

import os

TEXT = """STUDIO PRODUCT PHOTO - fill 5 slots, paste, sell
TEMPLATE: 'Studio e-commerce photo of [PRODUCT+material+colour] on [BACKGROUND: seamless matte-white sweep], [LIGHTING: softbox key 45° left, bounce fill, soft shadow below], [CAMERA: 45° three-quarter, 85mm, f/8, sharp front-to-back], [STYLE: minimalist premium catalogue, true colour, faint reflection], photorealistic 4K, no props/hands/text/watermark'
EXAMPLE: 'Studio e-commerce photo of a matte sage-green steel bottle on a seamless matte-white sweep, softbox key 45° left, bounce fill, soft shadow below, 45° three-quarter, 85mm, f/8, sharp front-to-back, minimalist premium catalogue, true colour, faint reflection, photorealistic 4K, no props/hands/text/watermark'
Swap only bracketed words; settings stay locked."""


def main() -> None:
    # Both halves of the gate: characters and words.
    assert 1 <= len(TEXT) <= 780, len(TEXT)
    assert len(TEXT.split()) < 120, len(TEXT.split())
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
