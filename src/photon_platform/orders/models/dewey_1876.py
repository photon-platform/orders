"""Vision-verified 1,000-class data model for Melvil Dewey's 1876 Amherst first edition."""

from __future__ import annotations

import json
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

__all__ = [
    "Dewey1876Entry",
    "compare_1876_to_modern",
    "load_dewey_1876",
    "lookup_dewey_1876",
    "search_dewey_1876",
]

_DATA_FILE = (
    Path(__file__).resolve().parents[4] / "resources" / "dewey_1876" / "classes_1876.json"
)

_MODERN_DDC_MAP: dict[str, tuple[str, str]] = {
    "0": ("Computer science, information & general works", "A / Z"),
    "1": ("Philosophy & psychology", "B"),
    "2": ("Religion", "BL–BX"),
    "3": ("Social sciences", "H / J / K / L"),
    "4": ("Language", "P"),
    "5": ("Science", "Q"),
    "6": ("Technology", "R / S / T"),
    "7": ("Arts & recreation", "M / N / GV"),
    "8": ("Literature", "P"),
    "9": ("History & geography", "C–G"),
}

_SECTION_SHIFTS: dict[str, tuple[str, str]] = {
    "019": ("020 Library & information sciences (moved out of 019 in ed. 2)", "Z665–718"),
    "020": ("090 Manuscripts & rare books (020 reassigned to Library Science)", "Z105–115"),
    "400": ("Language (renamed from Philology)", "P"),
    "513": ("Geometry (Dewey's 1876 Preface signature example 513.11)", "QA440–699"),
    "518": ("Numerical analysis (replaced 1876 Quaternions)", "QA297"),
    "548": ("Crystallography (bridges GEOMETOR & Linnaeus Regnum Lapideum)", "QD901–999"),
    "720": ("Architecture (unchanged anchor linking phiarchitect/orders)", "NA"),
    "780": ("Music (unchanged anchor linking harmonic-resonance/orders)", "M / ML / MT"),
}


@dataclass(frozen=True, slots=True)
class Dewey1876Entry:
    """Single three-digit entry from Dewey's 1876 Amherst schedule (folios 0021–0030)."""

    code: str
    label: str
    level: str
    parent: str
    folio: str


@lru_cache(maxsize=1)
def load_dewey_1876() -> dict[str, Dewey1876Entry]:
    """Load all 1,000 three-digit entries (``000`` through ``999``) from ``classes_1876.json``.

    Returns:
        Mapping from 3-digit string code (``"000"`` through ``"999"``) to :class:`Dewey1876Entry`.
    """
    raw = json.loads(_DATA_FILE.read_text(encoding="utf-8"))
    sections: dict[str, str] = raw["sections"]
    entries: dict[str, Dewey1876Entry] = {}
    for code, label in sorted(sections.items()):
        num = int(code)
        hundreds = num // 100
        folio = f"{21 + hundreds:04d}"
        if code.endswith("00"):
            level = "class"
            parent = ""
        elif code.endswith("0"):
            level = "division"
            parent = f"{hundreds}00"
        else:
            level = "section"
            parent = f"{(num // 10) * 10:03d}"
        entries[code] = Dewey1876Entry(
            code=code,
            label=label,
            level=level,
            parent=parent,
            folio=folio,
        )
    return entries


def lookup_dewey_1876(code: str) -> Dewey1876Entry:
    """Look up a single 1876 Amherst three-digit class/division/section code.

    Args:
        code: Numeric string (padded to 3 digits, e.g. ``"513"`` or ``"19"``).

    Returns:
        Matching :class:`Dewey1876Entry`.

    Raises:
        KeyError: If ``code`` is not in ``000``–``999``.
    """
    norm = str(code).strip().zfill(3)
    table = load_dewey_1876()
    if norm not in table:
        raise KeyError(f"Unknown Dewey 1876 code: {code!r}")
    return table[norm]


def search_dewey_1876(query: str) -> list[Dewey1876Entry]:
    """Case-insensitive substring search across all 1,000 Dewey 1876 headings.

    Args:
        query: Search text to match against heading labels or codes.

    Returns:
        Ordered list of matching :class:`Dewey1876Entry` instances.
    """
    needle = query.strip().lower()
    if not needle:
        return []
    return [
        entry
        for entry in load_dewey_1876().values()
        if needle in entry.label.lower() or needle == entry.code
    ]


def compare_1876_to_modern(code: str) -> dict[str, str]:
    """Compare an 1876 Amherst heading against modern DDC and Library of Congress (LCC).

    Args:
        code: Three-digit Dewey code (``"000"``–``"999"``).

    Returns:
        Dictionary showing 1876 label, modern DDC equivalent, and LCC crosswalk class.
    """
    entry = lookup_dewey_1876(code)
    modern_class, lcc_class = _MODERN_DDC_MAP[entry.code[0]]
    shift_note, exact_lcc = _SECTION_SHIFTS.get(
        entry.code, (f"Modern Class {entry.code[0]}00 — {modern_class}", lcc_class)
    )
    return {
        "code": entry.code,
        "dewey_1876_label": entry.label or "(unassigned reserved slot in 1876)",
        "folio_1876": f"dewey_1876:{entry.folio}",
        "modern_ddc_note": shift_note,
        "lcc_crosswalk": exact_lcc,
    }
