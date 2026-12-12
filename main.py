"""The Fridge at 3 A.M. -- Code Red on Shelf Two.

Writes ONE image to /output/entry.png: the last squeeze of ketchup has
flatlined, the mustard is doing chest compressions and the egg is charging
two butter knives while the rest of the fridge watches under the bulb.
"""
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, "art.png")

MAX_BYTES = 1_048_576  # gate: at most 1 MiB
MAX_SIDE = 1024        # gate: at most 1024 x 1024 pixels
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def output_dir():
    """Default /output; MAKEFUN_OUTPUT_DIR or OUTDIR override it for local tests."""
    return (os.environ.get("MAKEFUN_OUTPUT_DIR")
            or os.environ.get("OUTDIR")
            or "/output")


def png_size(data):
    """Read width/height straight from the IHDR chunk (stdlib only)."""
    if data[:8] != PNG_SIG or data[12:16] != b"IHDR":
        raise ValueError("art.png is not a PNG")
    return struct.unpack(">II", data[16:24])


def check(data):
    if len(data) > MAX_BYTES:
        raise ValueError("image is %d bytes, over 1 MiB" % len(data))
    if not data.endswith(b"IEND\xaeB`\x82"):
        raise ValueError("PNG is truncated (no IEND)")
    w, h = png_size(data)
    if w > MAX_SIDE or h > MAX_SIDE:
        raise ValueError("image is %dx%d, over 1024" % (w, h))
    return w, h


def main():
    with open(ART, "rb") as f:
        data = f.read()
    w, h = check(data)

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    tmp = dest + ".tmp"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, dest)  # whole file appears at once, never half-written

    with open(dest, "rb") as f:
        check(f.read())
    print("wrote %s (%dx%d, %d bytes)" % (dest, w, h, len(data)))


if __name__ == "__main__":
    main()
