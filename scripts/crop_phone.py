"""Crop a phone-sized app-mode browser window to its viewport (no browser chrome)."""

from pathlib import Path
import sys

from PIL import Image

BASE = Path(__file__).resolve().parent.parent
PHONE = BASE / "screenshots" / "phone"


def crop(source: Path, target: Path) -> None:
    image = Image.open(source).convert("RGB")
    gray = image.convert("L")
    width, height = image.size
    center_x = width // 2

    # Window columns: the app window is light/coloured, the desktop around it
    # is black. Search around the centre and ignore icons/taskbar edges.
    left = center_x
    while left > 40 and max(gray.getpixel((left - 1, y)) for y in range(100, min(height - 60, 500), 20)) > 25:
        left -= 1
    right = center_x
    while right < width - 40 and max(gray.getpixel((right + 1, y)) for y in range(100, min(height - 60, 500), 20)) > 25:
        right += 1
    if right - left < 250:
        # Fallback: app-mode window was launched at 430 px wide.
        left, right = center_x - 215, center_x + 215

    # First app row: browser chrome is dark (<80), app content (including a
    # coloured app bar) is brighter than that.
    top = None
    window_width = right - left
    for y in range(15, min(height, 240)):
        bright = sum(
            1 for x in range(left + 5, right - 5, 4) if gray.getpixel((x, y)) > 100
        )
        if bright > 0.6 * (window_width / 4):
            top = y
            break
    if top is None:
        raise RuntimeError(f"no app content found in {source}")

    bottom = height - 45  # exclude the desktop taskbar
    for y in range(height - 45, top, -1):
        if gray.getpixel((center_x, y)) < 25:
            bottom = y - 1
            break

    image.crop((left, top, min(right + 1, width), bottom + 1)).save(target)
    print(f"{source.name} -> {target.name} {Image.open(target).size}")


if __name__ == "__main__":
    crop(Path(sys.argv[1]), PHONE / sys.argv[2])
