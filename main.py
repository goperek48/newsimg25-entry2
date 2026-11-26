"""news-image-20261125, final entry (v2).

A newspaper front page summing up Wednesday 25 November 2026: the lead
is Ukraine's sea-drone strike on the Russian corvette Merkury in Benghazi
harbour, with Shenzhou-24 carrying Pakistan's first astronaut, the Huawei
verdict in Brooklyn, and the Houthi strike on Riyadh's PIF Tower below it.

The page itself lives in entry.png next to this file (three generated news
photographs plus a drawn skyline, composed with PIL at build time). This
program only places that file where the grader expects it and proves the
copy is intact: a whole PNG, at most 1 MiB, at most 1024x1024, byte-for-byte
the file in the repository. It uses nothing but the standard library, needs
no network, and writes the same bytes on every run.

Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import binascii
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_header(data):
    """Check the PNG signature and return (width, height) from IHDR."""
    if data[:8] != PNG_MAGIC:
        raise ValueError("entry.png does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def verify_png_chunks(data):
    """Walk every PNG chunk, checking lengths, CRCs and the IEND terminator.

    The gate rejects a truncated or corrupt file, so a bare signature check
    is not enough: each chunk's declared length must fit inside the file,
    its CRC32 must match the bytes it covers, at least one IDAT must be
    present, and nothing may follow IEND.
    """
    pos = 8
    seen_idat = False
    seen_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError(f"PNG chunk header truncated at offset {pos}")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        end = pos + 12 + length
        if end > len(data):
            raise ValueError(f"PNG chunk {kind!r} overruns the file")
        stored_crc = struct.unpack(">I", data[end - 4:end])[0]
        actual_crc = binascii.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise ValueError(f"PNG chunk {kind!r} fails its CRC check")
        if kind == b"IDAT":
            seen_idat = True
        if kind == b"IEND":
            seen_iend = True
            if end != len(data):
                raise ValueError("bytes follow the PNG IEND chunk")
            break
        pos = end
    if not seen_idat:
        raise ValueError("PNG has no IDAT chunk")
    if not seen_iend:
        raise ValueError("PNG has no IEND chunk")


def file_sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 16), b""):
            digest.update(chunk)
    return digest.hexdigest()


def copy_entry(out_dir):
    """Copy entry.png into out_dir and check the copy against the source."""
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE_IMAGE, dest)

    with open(dest, "rb") as handle:
        data = handle.read()
    width, height = read_png_header(data)
    verify_png_chunks(data)
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit(f"entry.png is {width}x{height}, over 1024x1024")
    if file_sha256(dest) != file_sha256(SOURCE_IMAGE):
        raise SystemExit("copied entry.png differs from the source image")
    return dest, len(data), width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dest, size, width, height = copy_entry(out_dir)
    print(f"wrote {dest} ({size} bytes, {width}x{height})")
    print(f"sha256 {file_sha256(dest)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
