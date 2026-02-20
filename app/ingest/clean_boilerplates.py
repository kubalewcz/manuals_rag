from collections import Counter

def _top_lines(text: str, n: int = 6) -> list[str]:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return lines[:n]

def _bottom_lines(text: str, n: int = 6) -> list[str]:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return lines[-n:] if len(lines) >= n else lines

def detect_boilerplate(pages: list[str], n_lines: int = 6, min_frac: float = 0.3) -> tuple[set[str], set[str]]:
    """
    Returns (headers_set, footers_set) detected from repeated lines.
    min_frac=0.6 means: line must appear on >=60% pages.
    """
    top = Counter()
    bottom = Counter()
    for p in pages:
        top.update(_top_lines(p, n_lines))
        bottom.update(_bottom_lines(p, n_lines))

    threshold = max(1, int(len(pages) * min_frac + 0.999))  # ceil
    print(len(pages) * min_frac)

    headers = {line for line, c in top.items() if c >= threshold}
    footers = {line for line, c in bottom.items() if c >= threshold}
    return headers, footers

def strip_boilerplate(text: str, headers: set[str], footers: set[str], n_lines: int = 5) -> str:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]

    # first n_lines
    i = 0
    while i < min(n_lines, len(lines)):
        if lines[i] in headers:
            lines.pop(i)
        else:
            i += 1

    # last n_lines
    i = len(lines) - 1
    while i >= max(0, len(lines) - n_lines):
        if lines[i] in footers:
            lines.pop(i)
        i -= 1

    return "\n".join(lines)