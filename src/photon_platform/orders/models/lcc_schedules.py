"""Executable Library of Congress Classification (LCC) schedule model & Mount Angel spatial map.

Loads the vision-verified 50-folio official US Public-Domain LCC Outlines
(Classes ``B``, ``N``, ``Q``, ``Z``) from ``resources/lcc/schedules_na_qa_bx_z.json``,
resolves any LCC call number to its containing schedule hierarchy and physical floor
in Alvar Aalto's Mount Angel Abbey Library, and renders a 5-layer ``.euclid-graphic``
architectural cross-section SVG.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

from ..parametric import MOUNT_ANGEL_SHELF_MAP, MountAngelShelfZone, parse_lcc_call_number

__all__ = [
    "DEFAULT_LCC_SCHEDULES_PATH",
    "LCCScheduleRange",
    "load_lcc_schedules",
    "lookup_lcc_range",
    "mount_angel_bay_for_call_number",
    "render_mount_angel_lcc_svg",
    "search_lcc_schedules",
]

DEFAULT_LCC_SCHEDULES_PATH = (
    Path(__file__).resolve().parents[4] / "resources" / "lcc" / "schedules_na_qa_bx_z.json"
)


@dataclass(frozen=True, slots=True)
class LCCScheduleRange:
    """One official range entry from the captured Library of Congress Classification Outlines."""

    subclass: str
    start: float
    end: float
    range_label: str
    heading: str
    parent: str
    folio: str
    mount_angel_level: str

    @property
    def span(self) -> float:
        """Numeric span width used to order matches from most specific to broadest."""
        return float(self.end) - float(self.start)

    def contains(self, subclass: str, number: float) -> bool:
        """Return True when ``subclass`` matches and ``number`` falls within ``[start, end]``."""
        return self.subclass.upper() == subclass.upper() and self.start <= number <= self.end

    def to_dict(self) -> dict[str, Any]:
        """Serialize this schedule range entry to a plain dictionary."""
        return asdict(self)


@lru_cache(maxsize=4)
def load_lcc_schedules(path: str | Path | None = None) -> tuple[LCCScheduleRange, ...]:
    """Load the structured LCC schedule ranges for Classes B, N, Q, and Z.

    Args:
        path: Optional override path to ``schedules_na_qa_bx_z.json``.

    Returns:
        Immutable tuple of :class:`LCCScheduleRange` instances.
    """
    src = Path(path) if path is not None else DEFAULT_LCC_SCHEDULES_PATH
    raw = json.loads(src.read_text(encoding="utf-8"))
    return tuple(
        LCCScheduleRange(
            subclass=str(e["subclass"]),
            start=float(e["start"]),
            end=float(e["end"]),
            range_label=str(e["range_label"]),
            heading=str(e["heading"]),
            parent=str(e["parent"]),
            folio=str(e["folio"]),
            mount_angel_level=str(e["mount_angel_level"]),
        )
        for e in raw.get("entries", [])
    )


def lookup_lcc_range(
    call_number: str, *, path: str | Path | None = None
) -> list[LCCScheduleRange]:
    """Resolve an LCC call number to all matching official outline ranges (narrowest first).

    Args:
        call_number: Valid LCC call number string such as ``"NA2515 .V5 1567"``,
            ``"NA2810 .V5 1562"``, ``"QA451 .H4 1926"``, or ``"BX3001 .B4"``.
        path: Optional override path to ``schedules_na_qa_bx_z.json``.

    Returns:
        List of matching :class:`LCCScheduleRange` entries ordered from narrowest span
        to broadest enclosing class.
    """
    parsed = parse_lcc_call_number(call_number)
    num = float(parsed.class_number)
    matches = [
        entry
        for entry in load_lcc_schedules(path)
        if entry.contains(parsed.class_letters, num)
    ]
    matches.sort(key=lambda e: (e.span, e.start))
    return matches


def search_lcc_schedules(
    query: str, *, path: str | Path | None = None
) -> list[LCCScheduleRange]:
    """Search captured LCC outline schedules by subclass, call-number range, or heading.

    Args:
        query: Case-insensitive search term (e.g., ``"Architecture"``, ``"Monasticism"``,
            ``"Geometry"``, or ``"Z696"``).
        path: Optional override path to ``schedules_na_qa_bx_z.json``.

    Returns:
        List of matching :class:`LCCScheduleRange` records.
    """
    needle = query.strip().lower()
    if not needle:
        return list(load_lcc_schedules(path))
    return [
        entry
        for entry in load_lcc_schedules(path)
        if needle in entry.subclass.lower()
        or needle in entry.range_label.lower()
        or needle in entry.heading.lower()
        or needle in entry.mount_angel_level.lower()
    ]


def _resolve_mount_angel_zone(class_letters: str, num: float) -> MountAngelShelfZone:
    """Map an LCC subclass + number to its primary Mount Angel Abbey Library shelf zone."""
    cls = class_letters.upper()
    main = cls[0]
    # Special reference / architectural / monastic priority zones at Mount Angel
    if cls == "Z" and 662 <= num <= 720:
        return MOUNT_ANGEL_SHELF_MAP[0]  # Main Entry & Control (Library Science / Bibliography)
    if cls == "BX" and 1970 <= num <= 4700:
        return MOUNT_ANGEL_SHELF_MAP[1]  # Mezzanine Reference Gallery (Liturgy & Monasticism)
    if cls == "NA" and 2500 <= num <= 5621:
        return MOUNT_ANGEL_SHELF_MAP[1]  # Mezzanine Reference Gallery (Treatises, Orders, Sacred)
    if main == "A":
        return MOUNT_ANGEL_SHELF_MAP[0]
    if main in {"B", "C", "D", "E", "F", "M", "N", "P"}:
        return MOUNT_ANGEL_SHELF_MAP[2]  # Level 2 — Upper General Stacks
    return MOUNT_ANGEL_SHELF_MAP[3]  # Level 1 — Lower Stacks & Vaults (G-L, Q, T, Z)


def mount_angel_bay_for_call_number(
    call_number: str, *, path: str | Path | None = None
) -> dict[str, Any]:
    """Map any LCC call number to its official outline range and Mount Angel physical floor.

    Args:
        call_number: Valid LCC call number (e.g. ``"NA2810 .V5 1562"`` or ``"QA451 .H4 1926"``).
        path: Optional override path to ``schedules_na_qa_bx_z.json``.

    Returns:
        Dictionary with parsed call number, narrowest schedule match, full hierarchy,
        and Mount Angel Abbey Library floor/elevation/furniture/daylight specification.
    """
    parsed = parse_lcc_call_number(call_number)
    matches = lookup_lcc_range(call_number, path=path)
    zone = _resolve_mount_angel_zone(parsed.class_letters, float(parsed.class_number))
    primary = matches[0] if matches else None
    return {
        "call_number": parsed.canonical,
        "class_letters": parsed.class_letters,
        "class_number": float(parsed.class_number),
        "primary_schedule": primary.to_dict() if primary else None,
        "schedule_hierarchy": [m.range_label for m in matches],
        "mount_angel_level": zone.level_name,
        "elevation_ft": zone.elevation_ft,
        "stack_furniture": zone.stack_furniture,
        "daylight_character": zone.daylight_character,
        "folio_ref": f"lcc:{primary.folio}" if primary else "",
    }


def render_mount_angel_lcc_svg(width: int = 960, height: int = 440) -> str:
    """Render a 5-layer dark-mode ``.euclid-graphic`` section diagram of Mount Angel LCC bays.

    Maps Alvar Aalto's four stepped hillside levels at Mount Angel Abbey Library (1970)
    directly to the four captured official LCC schedules (``B/BX``, ``N/NA``, ``Q/QA/QD``,
    and ``Z/ZA``). Pure static SVG with zero ``<script>`` tags.

    Args:
        width: SVG viewBox width in user units.
        height: SVG viewBox height in user units.

    Returns:
        Clean XML SVG string.
    """
    # Four architectural levels stepping down the north Willamette Valley bluff
    levels = [
        (
            "Main Entry & Control",
            "0'-0\"",
            "Z662–Z718 · A",
            "Library Architecture (Z679) · Classification (Z696) · Rare Exhibits",
            70,
            115,
            245,
            64,
            "#67e8f9",
        ),
        (
            "Mezzanine Reference Gallery",
            "-5'-4\"",
            "BX2400–4563 · NA2500–2817",
            "Benedictine Monasticism (BX3001) · Vitruvius & Vignola Orders (NA)",
            225,
            188,
            340,
            64,
            "#f59e0b",
        ),
        (
            "Level 2 — Upper General Stacks",
            "-14'-0\"",
            "B–F · M · N–NX · P",
            "Radial Birch Stacks: Theology, Sacred Music (M), Fine Arts & Architecture",
            325,
            262,
            385,
            64,
            "#a78bfa",
        ),
        (
            "Level 1 — Lower Stacks & Vaults",
            "-28'-6\"",
            "Q–QR · QA440–699 · QD · Z",
            "Euclid Geometry (QA451), Periodic Law (QD467), Linnaeus (QH–QL), Folios",
            430,
            336,
            455,
            64,
            "#34d399",
        ),
    ]

    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" class="euclid-graphic" '
        f'viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
        f'role="img" aria-label="Mount Angel Abbey Library Stepped LCC Section">',
        "  <style>",
        "    .bg { fill: #0b0e14; }",
        "    .grid { stroke: #1e293b; stroke-width: 1; stroke-dasharray: 4 6; }",
        "    .slope { fill: none; stroke: #475569; stroke-width: 2; stroke-dasharray: 8 5; }",
        "    .roof { fill: none; stroke: #e2e8f0; stroke-width: 2.5; }",
        "    .ray { stroke: #fde68a; stroke-width: 1.4; stroke-dasharray: 5 4; opacity: 0.7; }",
        "    .slab { fill: #131a26; stroke-width: 2; rx: 6; }",
        "    .title { fill: #f8fafc; font: 700 17px ui-sans-serif, system-ui, sans-serif; }",
        "    .sub { fill: #94a3b8; font: 400 11.5px ui-sans-serif, system-ui, sans-serif; }",
        "    .lbl { fill: #f1f5f9; font: 700 12.5px ui-sans-serif, system-ui, sans-serif; }",
        "    .code { font: 700 11.5px ui-monospace, SFMono-Regular, monospace; }",
        "    .note { fill: #cbd5e1; font: 400 10.5px ui-sans-serif, system-ui, sans-serif; }",
        "    .elev { fill: #94a3b8; font: 600 10.5px ui-monospace, SFMono-Regular, monospace; }",
        "  </style>",
        # Layer 1: Backdrop
        '  <g id="layer-backdrop">'
        f'<rect class="bg" x="0" y="0" width="{width}" height="{height}"/></g>',
        # Layer 2: Structural elevation grid & Aalto hillside section silhouette
        '  <g id="layer-structure">',
    ]
    for y in (115, 188, 262, 336):
        lines.append(f'    <line class="grid" x1="40" y1="{y}" x2="{width - 40}" y2="{y}"/>')
    # Aalto north-facing clerestory roof profile + hillside slope
    lines.append(
        '    <path class="roof" d="M 62 112 L 62 78 L 285 78 C 335 78 355 52 405 56 '
        'L 725 88 L 892 108 L 892 398"/>'
    )
    lines.append(
        '    <path class="slope" d="M 40 179 L 195 179 L 295 256 L 400 330 L 420 404 L 915 404"/>'
    )
    # Indirect north skylight rays entering clerestory scoop
    lines.append('    <line class="ray" x1="365" y1="68" x2="310" y2="184"/>')
    lines.append('    <line class="ray" x1="392" y1="70" x2="435" y2="184"/>')
    lines.append('    <line class="ray" x1="765" y1="108" x2="660" y2="258"/>')
    lines.append("  </g>")

    # Layer 3: Level slabs & LCC schedule blocks
    lines.append('  <g id="layer-slabs">')
    for _name, _elev, _codes, _desc, x, y, w, h, color in levels:
        lines.append(
            f'    <rect class="slab" x="{x}" y="{y}" width="{w}" height="{h}" stroke="{color}"/>'
        )
        lines.append(
            f'    <rect x="{x}" y="{y}" width="6" height="{h}" rx="2" fill="{color}"/>'
        )
    lines.append("  </g>")

    # Layer 4: Connectors / datum markers
    lines.append('  <g id="layer-markers">')
    for _name, elev, _codes, _desc, x, y, _w, _h, color in levels:
        lines.append(f'    <circle cx="{x}" cy="{y + 18}" r="4" fill="{color}"/>')
        lines.append(
            f'    <text class="elev" x="{x - 10}" y="{y + 22}" text-anchor="end">'
            f"{escape(elev)}</text>"
        )
    lines.append("  </g>")

    # Layer 5: Typography & annotations
    lines.append('  <g id="layer-labels">')
    lines.append(
        '    <text class="title" x="48" y="34">Mount Angel Abbey Library (Alvar Aalto, 1970) '
        "— Spatial LCC Stack Section</text>"
    )
    lines.append(
        '    <text class="sub" x="48" y="53">Four stepped hillside floors wired directly to '
        "official Library of Congress Classification Outlines (B/BX · N/NA · Q/QA–QR · Z/ZA)</text>"
    )
    lines.append(
        '    <text class="sub" x="430" y="74">North Clerestory Light Scoop →</text>'
    )
    for name, _elev, codes, desc, x, y, _w, _h, color in levels:
        lines.append(
            f'    <text class="lbl" x="{x + 16}" y="{y + 21}">{escape(name)}</text>'
        )
        lines.append(
            f'    <text class="code" x="{x + 16}" y="{y + 39}" fill="{color}">'
            f"{escape(codes)}</text>"
        )
        lines.append(
            f'    <text class="note" x="{x + 16}" y="{y + 55}">{escape(desc)}</text>'
        )
    lines.append("  </g>")
    lines.append("</svg>\n")
    return "\n".join(lines)
