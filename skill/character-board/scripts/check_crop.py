"""Read-only pixel check for an authorized rectangular center-head edit."""

import argparse
from pathlib import Path

try:
    from PIL import Image, ImageChops, __version__
except ImportError:
    raise SystemExit("NOT VERIFIED: Pillow 10+ required")
if int(__version__.split(".")[0]) < 10:
    raise SystemExit("NOT VERIFIED: Pillow 10+ required")


def compare(before, after, box):
    width, height = before.size
    if before.size != after.size or before.mode != after.mode:
        raise ValueError("Canvas size or pixel mode changed")
    for key in ("icc_profile", "srgb", "gamma", "chromaticity", "transparency"):
        if before.info.get(key) != after.info.get(key):
            raise ValueError(f"Color or transparency metadata changed: {key}")
    left, top, right, bottom = box
    if not (0 <= left < right <= width and 0 <= top < bottom <= height):
        raise ValueError("Invalid edit bounds")
    if left == 0 and top == 0 and right == width and bottom == height:
        raise ValueError("The entire canvas cannot be the edit region")
    changed = ImageChops.difference(before, after).getbbox(alpha_only=False)
    if changed is None:
        raise ValueError("No pixel changes found")
    x0, y0, x1, y1 = changed
    if x0 < left or y0 < top or x1 > right or y1 > bottom:
        raise ValueError(f"Protected pixels changed; actual bounds: {changed}")
    return changed


def validate_png(image):
    # Pillow exposes some 16-bit PNGs as RGB. Reject before comparing decoded bytes.
    with Path(image.filename).open("rb") as stream:
        header = stream.read(26)
    if (image.format != "PNG" or header[24:26] not in (bytes([8, 2]), bytes([8, 6]))
            or image.n_frames != 1 or image.getexif().get(274, 1) != 1):
        raise ValueError("Expected a single upright 8-bit RGB or RGBA PNG")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("box", nargs=4, type=int, metavar="COORD",
                        help="left top right bottom, exclusive right and bottom")
    args = parser.parse_args()
    try:
        with Image.open(args.before) as original, Image.open(args.after) as edited:
            validate_png(original)
            validate_png(edited)
            changed = compare(original, edited, args.box)
    except (OSError, ValueError, Image.DecompressionBombError) as exc:
        parser.exit(1, f"NOT VERIFIED: {exc}\n")
    print(f"Changes confined to {changed}. Check the neckline and layout visually.")


if __name__ == "__main__":
    main()
