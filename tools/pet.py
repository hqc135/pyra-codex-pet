"""Check and package the Pyra Codex pet. Requires Python 3.10+ and Pillow."""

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
    if meta["id"] != "pyra-motion-hd" or meta["spritesheetPath"] != "spritesheet.webp":
        raise ValueError("Unexpected pet ID or sprite path")
    if not meta["displayName"].strip() or not meta["description"].strip():
        raise ValueError("Name and description are required")
    if sheet.stat().st_size > 20 * 1024 * 1024:
        raise ValueError("WebP exceeds 20 MiB")
    with Image.open(sheet) as image:
        if (image.format, image.mode, image.size, image.n_frames) != ("WEBP", "RGBA", SIZE, 166):
            raise ValueError("Expected a transparent 1536 x 2288 WebP with 166 frames")
        if image.info.get("loop") != 0 or meta.get("spriteVersionNumber") != 2:
            raise ValueError("Expected an infinite loop and sprite version 2")
        signatures = [set() for _ in range(5)]
        fixed = {}
        for index in range(image.n_frames):
            image.seek(index)
            image.load()
            if image.info["duration"] != 40:
                raise ValueError(f"Frame {index} must last 40 ms")
            first = {}
            for path, box in cells():
                row, col = box[1] // CELL[1], box[0] // CELL[0]
                tile = image.crop(box)
                low, high = tile.getchannel("A").getextrema()
                if path is None:
                    if high:
                        raise ValueError(f"Unexpected pixels at {box} in frame {index}")
                    continue
                if low or high < 128:
                    raise ValueError(f"Invalid alpha in {path}, frame {index}")
                digest = hashlib.sha256(tile.convert("RGBa").tobytes()).digest()
                if row >= 5 or (row == 0 and col == 6):
                    if fixed.setdefault(path, digest) != digest:
                        raise ValueError(f"Static cell changed in {path}, frame {index}")
                else:
                    if first.setdefault(row, digest) != digest:
                        raise ValueError(f"Unsynchronized {path}, frame {index}")
                    signatures[row].add(digest)
        if any(len(values) < 2 for values in signatures):
            raise ValueError("An animated row is frozen")


def package(sheet):
    check(sheet)
    BUILD.mkdir(exist_ok=True)
    archive = BUILD / "Pyra-Motion.zip"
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
    parser.add_argument("command", choices=["check", "pack"])
    command = parser.parse_args().command
    if command == "check":
        check(ROOT / "spritesheet.webp")
        print("OK: 166 frames, 25 fps, 5 synchronized animation rows")
    else:
        package(ROOT / "spritesheet.webp")
