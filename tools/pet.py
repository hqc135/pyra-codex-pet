"""Check, unpack and package the Pyra Codex pet. Requires Python 3.10+ and Pillow."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
CELL = 192, 208
SIZE = CELL[0] * 8, CELL[1] * 11
ROWS = (
    ("idle", 7),  # Six frames and the neutral pose in column 6.
    ("running-right", 8),
    ("running-left", 8),
    ("waving", 4),
    ("jumping", 5),
    ("failed", 8),
    ("waiting", 6),
    ("running", 6),
    ("review", 6),
    ("look-right-arc", 8),
    ("look-left-arc", 8),
)


def cells():
    for row, (state, count) in enumerate(ROWS):
        for column in range(8):
            x, y = column * CELL[0], row * CELL[1]
            path = Path(state) / f"{column:02d}.png" if column < count else None
            yield path, (x, y, x + CELL[0], y + CELL[1])


def check(sheet):
    meta = json.loads((ROOT / "pet.json").read_text(encoding="utf-8"))
    if meta["id"] != "pyra-cel" or meta["spritesheetPath"] != "spritesheet.webp":
        raise ValueError("Unexpected pet ID or sprite path")
    if not meta["displayName"].strip() or not meta["description"].strip():
        raise ValueError("Name and description are required")
    if sheet.stat().st_size > 20 * 1024 * 1024:
        raise ValueError("WebP exceeds 20 MiB")
    with Image.open(sheet) as image:
        if (image.format, image.mode, image.size, image.n_frames) != ("WEBP", "RGBA", SIZE, 1):
            raise ValueError(f"Expected a single transparent {SIZE} WebP")
        alpha = image.getchannel("A")
        for path, box in cells():
            channel = alpha.crop(box)
            if path is None:
                if channel.getbbox():
                    raise ValueError(f"Unused cell has visible pixels at {box}")
            else:
                low, high = channel.getextrema()
                if low != 0 or high < 128:
                    raise ValueError(f"Missing transparency or empty artwork in {path}")
        return image.copy()


def unpack():
    image = check(ROOT / "spritesheet.webp")
    target = BUILD / "frames"
    # Refuse to overwrite frames that someone may already be editing.
    target.mkdir(parents=True, exist_ok=False)
    for path, box in cells():
        if path is not None:
            destination = target / path
            destination.parent.mkdir(exist_ok=True)
            image.crop(box).save(destination)
    print("Extracted 74 PNGs into build/frames")


def compose():
    image = Image.new("RGBA", SIZE)
    for path, box in cells():
        if path is not None:
            with Image.open(BUILD / "frames" / path) as frame:
                if frame.size != CELL or frame.mode != "RGBA":
                    raise ValueError(f"Expected a {CELL} RGBA frame at {path}")
                image.paste(frame, box)
    sheet = BUILD / "spritesheet.webp"
    image.save(sheet, lossless=True, method=6, exact=True)
    if check(sheet).tobytes() != image.tobytes():
        raise ValueError("WebP round trip changed pixels")
    return sheet


def package(sheet):
    check(sheet)
    BUILD.mkdir(exist_ok=True)
    archive = BUILD / "Pyra-Cel.zip"
    files = {"pet.json": (ROOT / "pet.json").read_bytes(), "spritesheet.webp": sheet.read_bytes()}
    with ZipFile(archive, "w") as z:
        for name, data in files.items():
            entry = ZipInfo(name, (1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            z.writestr(entry, data)
    with ZipFile(archive) as z:
        if z.namelist() != list(files) or any(z.read(k) != v for k, v in files.items()):
            raise ValueError("Package verification failed")
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    line = f"{digest}  {archive.name}\n"
    (BUILD / "SHA256SUMS").write_bytes(line.encode("ascii"))
    print(line, end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["check", "unpack", "pack", "rebuild"])
    command = parser.parse_args().command
    if command == "check":
        check(ROOT / "spritesheet.webp")
        print("OK: 73 animation poses, 1 neutral pose, 14 transparent cells")
    elif command == "unpack":
        unpack()
    else:
        package(compose() if command == "rebuild" else ROOT / "spritesheet.webp")
