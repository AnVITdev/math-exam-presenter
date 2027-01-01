"""Verify compiled PDF page count and bookmark outline entries."""

from __future__ import annotations

import argparse
import re
import sys
import zlib
from pathlib import Path


def _extract_searchable_chunks(data: bytes) -> list[bytes]:
    """Return raw PDF bytes plus decompressed FlateDecode/ObjStm streams."""
    chunks = [data]
    for match in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", data, flags=re.DOTALL):
        raw_stream = match.group(1)
        try:
            chunks.append(zlib.decompress(raw_stream))
        except zlib.error:
            pass
    return chunks


def inspect_pdf(path: Path) -> tuple[int, int]:
    """Return (page_count, bookmark_title_count) from PDF (including compressed ObjStm)."""
    data = path.read_bytes()
    chunks = _extract_searchable_chunks(data)
    combined = b"\n".join(chunks)

    pages_counts = [
        int(m.group(1))
        for m in re.finditer(rb"/Type\s*/Pages\b[^>]*?/Count\s+(\d+)", combined)
    ]
    if pages_counts:
        pages = max(pages_counts)
    else:
        pages = len(re.findall(rb"/Type\s*/Page\b(?!s)", combined))

    titles = len(re.findall(rb"/Title\s*(?:\(|<)", combined))
    return pages, titles


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify PDF page count and bookmark outline presence."
    )
    parser.add_argument("pdf_path", help="Path to compiled PDF file.")
    parser.add_argument(
        "--min-bookmarks",
        type=int,
        default=1,
        help="Minimum expected bookmark entries (default: 1).",
    )
    args = parser.parse_args()

    pdf = Path(args.pdf_path)
    if not pdf.exists():
        print(f"[ERROR] PDF file not found: {pdf}", file=sys.stderr)
        return 1

    if not pdf.is_file():
        print(f"[ERROR] Expected a PDF file, got: {pdf}", file=sys.stderr)
        return 1

    pages, titles = inspect_pdf(pdf)
    print(f"PDF: {pdf.name} | Pages: {pages} | Bookmarks (/Title): {titles}")

    if pages == 0:
        print("[ERROR] PDF has 0 pages.", file=sys.stderr)
        return 1
    if titles < args.min_bookmarks:
        print(
            f"[ERROR] Bookmark count ({titles}) is below minimum ({args.min_bookmarks}). "
            "Check hyperref/bookmark packages and compile twice with xelatex.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
