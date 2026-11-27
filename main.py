"""Entry program for the make.fun bounty news-image-20261126.

The bounty, "Sum up 26 November's world news in one image", asks for a
single picture that carries the whole of one day: the tariffs proposed
in Washington, the tanker fire on Cairo's ring road, the Houthi strike
claims against Saudi Arabia, the AI-led slide on Wall Street, the
exchange of blows between Ukraine and Russia, and the first Pakistani
astronaut stepping aboard China's Tiangong station.

That picture already exists as entry.png, committed next to this file
in the repository root. This program's only job is to deliver it,
unchanged, to the place the harness reads: /output/entry.png.

Before copying, the program checks the source is really a PNG and is
exactly EXPECTED_BYTES long, so a truncated or swapped file fails
loudly instead of being judged as the entry. If /output cannot be
created, delivery falls back to ./output/entry.png beside the working
directory, and the ENTRY_OUTPUT_PATH environment variable overrides
the destination entirely for local testing.

After the copy, the program prints the sha256 prefix of the delivered
bytes, so a human can confirm at a glance that what landed is the
composed image and not something else. There is no network access, no
randomness and no clock involved: every run delivers identical bytes.

The picture itself squeezes six stories from 26 November into six
panels arranged around a central globe, one headline per panel, so
the day can be read in a single glance from any side of the frame.

The six panels were picked so the whole day can be understood from
the picture alone, with no caption needed outside the frame. The
tariffs story leads the layout because it touches the most countries
at once, so it sets the scale the other five stories sit inside.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "entry.png")
EXPECTED_BYTES = 587605
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def source_looks_like_the_composed_image(path):
    """Return True only if path is a PNG of exactly the expected size."""
    try:
        if os.path.getsize(path) != EXPECTED_BYTES:
            return False
        with open(path, "rb") as handle:
            return handle.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE
    except OSError:
        return False


def choose_destination():
    """Pick where the entry image should be delivered."""
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return override
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.png"
    except OSError:
        fallback_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        return os.path.join(fallback_dir, "entry.png")


# Copy byte-for-byte so the judges see exactly the composed picture, untouched.
def deliver_image(source, destination):
    """Copy source to destination byte-for-byte and return the path."""
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(source, destination)
    return destination


def delivered_fingerprint(path):
    """Return the first 16 hex characters of the file's sha256 digest."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()[:16]


def main():
    if not source_looks_like_the_composed_image(SOURCE_PATH):
        print(
            "error: entry.png next to main.py is missing, is not a PNG, "
            f"or is not exactly {EXPECTED_BYTES} bytes; refusing to deliver",
            file=sys.stderr,
        )
        return 1
    destination = deliver_image(SOURCE_PATH, choose_destination())
    if not source_looks_like_the_composed_image(destination):
        print(f"error: delivered copy at {destination} failed verification", file=sys.stderr)
        return 1
    print(f"delivered {destination} sha256:{delivered_fingerprint(destination)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
