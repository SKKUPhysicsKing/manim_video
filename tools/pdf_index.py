"""Local page retrieval for PDF-to-animation jobs. Requires Poppler pdftotext."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unicodedata

CACHE = Path(__file__).resolve().parents[1] / "media" / "pdf"


def load_pages(pdf, cache=CACHE):
    with pdf.open("rb") as f:
        key = hashlib.file_digest(f, "sha256").hexdigest()
    directory = cache / key
    directory.mkdir(parents=True, exist_ok=True)
    index = directory / "pages-v1.json"
    if not index.exists():
        raw = subprocess.run(
            ["pdftotext", "-enc", "UTF-8", "-layout", str(pdf.resolve()), "-"],
            check=True, stdout=subprocess.PIPE,
        ).stdout.decode("utf-8", errors="replace")
        # Remove only the final separator. Interior blank pages keep their PDF numbers.
        pages = raw.removesuffix("\f").split("\f")
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=directory,
                                         delete=False) as tmp:
            json.dump(pages, tmp, ensure_ascii=False)
        Path(tmp.name).replace(index)
    return key, json.loads(index.read_text(encoding="utf-8"))


def select(spec, count):
    if not spec:
        return range(1, count + 1)
    numbers = {}
    for part in spec.split(","):
        first, sep, last = part.partition("-")
        a, b = int(first), int(last) if sep else int(first)
        if not 1 <= a <= b <= count:
            raise ValueError(f"expected a page or range within 1..{count}")
        numbers.update(dict.fromkeys(range(a, b + 1)))
    return numbers


def clean(text):
    return " ".join(unicodedata.normalize("NFC", text).split())


def rows(pages, spec=None, find=None, context=1):
    needle = clean(find).casefold() if find else None
    for n in select(spec, len(pages)):
        page = pages[n-1]
        lines = [s for line in page.splitlines() if (s := clean(line))]
        if needle:
            for i, line in enumerate(lines):
                if needle in line.casefold():
                    yield f"p{n} " + " | ".join(lines[max(0, i-context):i+context+1])
        elif spec:
            yield f"=== p{n} ===\n" + (page.strip("\n") or "[inspect image]")
        else:
            flag = " [inspect image]" if len(clean(page)) < 60 or "\ufffd" in page else ""
            yield f"p{n}{flag} " + " ".join(lines)[:86]


def bounded(lines, limit):
    result = ""
    for line in lines:
        result += ("\n" if result else "") + line
        if len(result) > limit:
            mark = "\n[truncated]"
            return result[:limit-len(mark)] + mark
    return result or "[no text matches]"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("--pages", help="1-based physical PDF pages, e.g. 1,5-7")
    ap.add_argument("--find", help="case-insensitive literal within one normalized line")
    ap.add_argument("--context", type=int, default=1, help="nonempty lines on each side")
    ap.add_argument("--limit", type=int, default=3000, help="maximum output characters")
    args = ap.parse_args()
    if not 100 <= args.limit <= 20000 or not 0 <= args.context <= 10:
        ap.error("use --limit 100..20000 and --context 0..10")
    try:
        key, pages = load_pages(args.pdf)
        # Validate even the part of the request beyond a truncated result.
        select(args.pages, len(pages))
        header = f"pdf={key[:16]} pages={len(pages)}\n"
        body = rows(pages, args.pages, args.find, args.context)
        print(header + bounded(body, args.limit - len(header) - 1))
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        ap.error(str(exc))


if __name__ == "__main__":
    main()
