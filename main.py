"""Just Browsing -- a square picture entry.

The scene, in one glance:

An orange tabby has folded itself into a small woven shopping
basket on a warm wooden kitchen table, the way cats fold into
anything that is exactly one cat too small. Only the head and
two front paws rise above the rim. The paws rest side by side,
neat as folded hands. The eyes are wide, round, and fixed on
the camera with the particular innocence of someone who has
already rehearsed an alibi.

Immediately beside the basket, a ceramic coffee mug lies on
its side. A dark glossy spill spreads across the tabletop and
reaches the edge, where a single drip is falling. Nobody saw
anything. The cat was just browsing. The basket, presumably,
was already there. The mug, presumably, fell out of sympathy.

Why this staging works for a visual-comedy pairing:

- The joke needs no caption; posture versus evidence is enough.
- The basket explains the cat's stillness and makes it funnier:
  a suspect who cannot flee, only pose.
- The spilled coffee supplies the crime scene in one shape.
- Warm morning light keeps the mood family-friendly and cozy.
- The cat stares straight out, recruiting the viewer as jury.
- Paws parked politely on the rim read as a sworn statement.
- The drip at the table edge adds a ticking-clock detail.
- Square framing keeps basket, cat, mug, and spill in one beat.

Composition notes:

The basket anchors the left-center of the frame while the
toppled mug balances it on the right, so the eye travels from
suspect to evidence and back again. The spill connects the two
halves of the story across the table surface. Background
kitchen shapes stay soft so nothing competes with the stare.

Technical notes:

The artwork ships as a PNG file beside this script and is read
from disk at runtime through a path derived from __file__, so
the entry works from any working directory. Bytes are copied
verbatim into the output directory named by the environment,
under the fixed name entry.png. No third-party libraries are
needed; the standard library handles paths and file copying.
The image itself is 1024 by 1024 pixels, square as required,
wordless, with no text or labels anywhere in the frame.

If the output directory does not exist yet, it is created.
If the source image is missing, the script fails loudly
instead of writing a placeholder, because a silent blank
entry would be worse than an honest error.

Verdict: not guilty. The cat was just browsing.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "just-browsing.png")
    destination = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    with open(source, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("just-browsing.png is not a PNG file")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    shutil.copyfile(source, destination)
    print("wrote", destination, os.path.getsize(destination), "bytes", f"{width}x{height}")


if __name__ == "__main__":
    main()
