from __future__ import annotations
import re
from typing import Iterable

price_re = re.compile(r"(\d[\d\s\u00A0]*)")

def parse_price(text: str) -> int:
    """
    Extract integer price (in RUB) from a string like '12 345 ₽'.
    Non-digit separators (space, NBSP) are stripped.
    """
    if not text:
        raise ValueError("Empty price text")
    m = price_re.search(text)
    if not m:
        raise ValueError(f"Could not parse price from: {text!r}")
    digits = re.sub(r"[^\d]", "", m.group(1))
    return int(digits)

def is_non_increasing(values: Iterable[int]) -> bool:
    last = None
    for v in values:
        if last is not None and v > last:
            return False
        last = v
    return True