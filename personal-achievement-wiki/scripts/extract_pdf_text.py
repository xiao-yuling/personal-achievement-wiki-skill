#!/usr/bin/env python3
import pathlib
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: extract_pdf_text.py <pdf>", file=sys.stderr)
        return 2
    pdf_path = pathlib.Path(sys.argv[1]).expanduser().resolve()
    if not pdf_path.exists():
        print(f"not found: {pdf_path}", file=sys.stderr)
        return 1
    try:
        import pdfplumber
    except ImportError:
        print("pdfplumber is required for PDF text extraction", file=sys.stderr)
        return 3
    with pdfplumber.open(pdf_path) as pdf:
        print(f"pages: {len(pdf.pages)}")
        for i, page in enumerate(pdf.pages, 1):
            text = page.extract_text() or ""
            print(f"\n--- page {i} ---")
            print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
