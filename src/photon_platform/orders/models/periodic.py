"""Exact 118-element Periodic Table, Mendeleev (1869/1871), and Charles Janet Left-Step models."""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from typing import Any
from xml.sax.saxutils import escape

__all__ = [
    "ELEMENTS_118",
    "MENDELEEV_PREDICTIONS",
    "ElementSpec",
    "JanetCell",
    "MendeleevPrediction",
    "electron_configuration",
    "janet_coordinates",
    "janet_period_lengths",
    "madelung_subshells",
    "render_iupac_periodic_svg",
    "render_janet_periodic_svg",
    "telluric_helix_point",
]

_L_LETTERS: tuple[str, ...] = ("s", "p", "d", "f")

# Complete 118 IUPAC elements: (Z, symbol, name, iupac_period, iupac_group, atomic_weight_str)
# Lanthanides (57-71) and Actinides (89-103) use iupac_group = 0 for f-block row placement.
_RAW_ELEMENTS: tuple[tuple[int, str, str, int, int, str], ...] = (
    (1, "H", "Hydrogen", 1, 1, "1.008"),
    (2, "He", "Helium", 1, 18, "4.0026"),
    (3, "Li", "Lithium", 2, 1, "6.94"),
    (4, "Be", "Beryllium", 2, 2, "9.0122"),
    (5, "B", "Boron", 2, 13, "10.81"),
    (6, "C", "Carbon", 2, 14, "12.011"),
    (7, "N", "Nitrogen", 2, 15, "14.007"),
    (8, "O", "Oxygen", 2, 16, "15.999"),
    (9, "F", "Fluorine", 2, 17, "18.998"),
    (10, "Ne", "Neon", 2, 18, "20.180"),
    (11, "Na", "Sodium", 3, 1, "22.990"),
    (12, "Mg", "Magnesium", 3, 2, "24.305"),
    (13, "Al", "Aluminium", 3, 13, "26.982"),
    (14, "Si", "Silicon", 3, 14, "28.085"),
    (15, "P", "Phosphorus", 3, 15, "30.974"),
    (16, "S", "Sulfur", 3, 16, "32.06"),
    (17, "Cl", "Chlorine", 3, 17, "35.45"),
    (18, "Ar", "Argon", 3, 18, "39.948"),
    (19, "K", "Potassium", 4, 1, "39.098"),
    (20, "Ca", "Calcium", 4, 2, "40.078"),
    (21, "Sc", "Scandium", 4, 3, "44.956"),
    (22, "Ti", "Titanium", 4, 4, "47.867"),
    (23, "V", "Vanadium", 4, 5, "50.942"),
    (24, "Cr", "Chromium", 4, 6, "51.996"),
    (25, "Mn", "Manganese", 4, 7, "54.938"),
    (26, "Fe", "Iron", 4, 8, "55.845"),
    (27, "Co", "Cobalt", 4, 9, "58.933"),
    (28, "Ni", "Nickel", 4, 10, "58.693"),
    (29, "Cu", "Copper", 4, 11, "63.546"),
    (30, "Zn", "Zinc", 4, 12, "65.38"),
    (31, "Ga", "Gallium", 4, 13, "69.723"),
    (32, "Ge", "Germanium", 4, 14, "72.630"),
    (33, "As", "Arsenic", 4, 15, "74.922"),
    (34, "Se", "Selenium", 4, 16, "78.971"),
    (35, "Br", "Bromine", 4, 17, "79.904"),
    (36, "Kr", "Krypton", 4, 18, "83.798"),
    (37, "Rb", "Rubidium", 5, 1, "85.468"),
    (38, "Sr", "Strontium", 5, 2, "87.62"),
    (39, "Y", "Yttrium", 5, 3, "88.906"),
    (40, "Zr", "Zirconium", 5, 4, "91.224"),
    (41, "Nb", "Niobium", 5, 5, "92.906"),
    (42, "Mo", "Molybdenum", 5, 6, "95.95"),
    (43, "Tc", "Technetium", 5, 7, "[98]"),
    (44, "Ru", "Ruthenium", 5, 8, "101.07"),
    (45, "Rh", "Rhodium", 5, 9, "102.91"),
    (46, "Pd", "Palladium", 5, 10, "106.42"),
    (47, "Ag", "Silver", 5, 11, "107.87"),
    (48, "Cd", "Cadmium", 5, 12, "112.41"),
    (49, "In", "Indium", 5, 13, "114.82"),
    (50, "Sn", "Tin", 5, 14, "118.71"),
    (51, "Sb", "Antimony", 5, 15, "121.76"),
    (52, "Te", "Tellurium", 5, 16, "127.60"),
    (53, "I", "Iodine", 5, 17, "126.90"),
    (54, "Xe", "Xenon", 5, 18, "131.29"),
    (55, "Cs", "Caesium", 6, 1, "132.91"),
    (56, "Ba", "Barium", 6, 2, "137.33"),
    (57, "La", "Lanthanum", 6, 0, "138.91"),
    (58, "Ce", "Cerium", 6, 0, "140.12"),
    (59, "Pr", "Praseodymium", 6, 0, "140.91"),
    (60, "Nd", "Neodymium", 6, 0, "144.24"),
    (61, "Pm", "Promethium", 6, 0, "[145]"),
    (62, "Sm", "Samarium", 6, 0, "150.36"),
    (63, "Eu", "Europium", 6, 0, "151.96"),
    (64, "Gd", "Gadolinium", 6, 0, "157.25"),
    (65, "Tb", "Terbium", 6, 0, "158.93"),
    (66, "Dy", "Dysprosium", 6, 0, "162.50"),
    (67, "Ho", "Holmium", 6, 0, "164.93"),
    (68, "Er", "Erbium", 6, 0, "167.26"),
    (69, "Tm", "Thulium", 6, 0, "168.93"),
    (70, "Yb", "Ytterbium", 6, 0, "173.05"),
    (71, "Lu", "Lutetium", 6, 3, "174.97"),
    (72, "Hf", "Hafnium", 6, 4, "178.49"),
    (73, "Ta", "Tantalum", 6, 5, "180.95"),
    (74, "W", "Tungsten", 6, 6, "183.84"),
    (75, "Re", "Rhenium", 6, 7, "186.21"),
    (76, "Os", "Osmium", 6, 8, "190.23"),
    (77, "Ir", "Iridium", 6, 9, "192.22"),
    (78, "Pt", "Platinum", 6, 10, "195.08"),
    (79, "Au", "Gold", 6, 11, "196.97"),
    (80, "Hg", "Mercury", 6, 12, "200.59"),
    (81, "Tl", "Thallium", 6, 13, "204.38"),
    (82, "Pb", "Lead", 6, 14, "207.2"),
    (83, "Bi", "Bismuth", 6, 15, "208.98"),
    (84, "Po", "Polonium", 6, 16, "[209]"),
    (85, "At", "Astatine", 6, 17, "[210]"),
    (86, "Rn", "Radon", 6, 18, "[222]"),
    (87, "Fr", "Francium", 7, 1, "[223]"),
    (88, "Ra", "Radium", 7, 2, "[226]"),
    (89, "Ac", "Actinium", 7, 0, "[227]"),
    (90, "Th", "Thorium", 7, 0, "232.04"),
    (91, "Pa", "Protactinium", 7, 0, "231.04"),
    (92, "U", "Uranium", 7, 0, "238.03"),
    (93, "Np", "Neptunium", 7, 0, "[237]"),
    (94, "Pu", "Plutonium", 7, 0, "[244]"),
    (95, "Am", "Americium", 7, 0, "[243]"),
    (96, "Cm", "Curium", 7, 0, "[247]"),
    (97, "Bk", "Berkelium", 7, 0, "[247]"),
    (98, "Cf", "Californium", 7, 0, "[251]"),
    (99, "Es", "Einsteinium", 7, 0, "[252]"),
    (100, "Fm", "Fermium", 7, 0, "[257]"),
    (101, "Md", "Mendelevium", 7, 0, "[258]"),
    (102, "No", "Nobelium", 7, 0, "[259]"),
    (103, "Lr", "Lawrencium", 7, 3, "[266]"),
    (104, "Rf", "Rutherfordium", 7, 4, "[267]"),
    (105, "Db", "Dubnium", 7, 5, "[268]"),
    (106, "Sg", "Seaborgium", 7, 6, "[269]"),
    (107, "Bh", "Bohrium", 7, 7, "[270]"),
    (108, "Hs", "Hassium", 7, 8, "[277]"),
    (109, "Mt", "Meitnerium", 7, 9, "[278]"),
    (110, "Ds", "Darmstadtium", 7, 10, "[281]"),
    (111, "Rg", "Roentgenium", 7, 11, "[282]"),
    (112, "Cn", "Copernicium", 7, 12, "[285]"),
    (113, "Nh", "Nihonium", 7, 13, "[286]"),
    (114, "Fl", "Flerovium", 7, 14, "[289]"),
    (115, "Mc", "Moscovium", 7, 15, "[290]"),
    (116, "Lv", "Livermorium", 7, 16, "[293]"),
    (117, "Ts", "Tennessine", 7, 17, "[294]"),
    (118, "Og", "Oganesson", 7, 18, "[294]"),
)


@dataclass(frozen=True, slots=True)
class ElementSpec:
    """Chemical element entry with exact atomic number and IUPAC coordinates."""

    z: int
    symbol: str
    name: str
    iupac_period: int
    iupac_group: int
    atomic_weight: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize element entry alongside its Madelung/Janet quantum coordinates.

        Returns:
            Dictionary combining IUPAC metadata and Janet quantum cell data.
        """
        data = asdict(self)
        jc = janet_coordinates(self.z)
        data["block"] = jc.block
        data["janet_period"] = jc.period
        data["janet_column"] = jc.column
        data["subshell"] = jc.subshell
        return data


@dataclass(frozen=True, slots=True)
class JanetCell:
    """Exact Charles Janet (1928) Left-Step quantum periodic coordinate for atomic number ``Z``."""

    z: int
    period: int
    column: int
    n: int
    l: int  # noqa: E741
    block: str
    subshell: str


@dataclass(frozen=True, slots=True)
class MendeleevPrediction:
    """Famous 1869/1871 blank-slot prediction by Dmitri Mendeleev vs. discovered reality."""

    mendeleev_name: str
    discovered_z: int
    discovered_symbol: str
    discovered_name: str
    discovery_year: int
    predicted_weight: str
    observed_weight: str
    predicted_density: str
    observed_density: str


ELEMENTS_118: tuple[ElementSpec, ...] = tuple(ElementSpec(*row) for row in _RAW_ELEMENTS)

MENDELEEV_PREDICTIONS: tuple[MendeleevPrediction, ...] = (
    MendeleevPrediction(
        "Eka-boron (Eb)", 21, "Sc", "Scandium", 1879, "44", "44.956", "3.5 g/cm³", "2.99 g/cm³"
    ),
    MendeleevPrediction(
        "Eka-aluminium (Ea)", 31, "Ga", "Gallium", 1875, "68", "69.723", "5.9 g/cm³", "5.91 g/cm³"
    ),
    MendeleevPrediction(
        "Eka-silicon (Es)", 32, "Ge", "Germanium", 1886, "72", "72.630", "5.5 g/cm³", "5.32 g/cm³"
    ),
    MendeleevPrediction(
        "Eka-manganese (Em)", 43, "Tc", "Technetium", 1937, "100", "[98]", "—", "11.5 g/cm³"
    ),
)

_PREDICTED_Z: frozenset[int] = frozenset(p.discovered_z for p in MENDELEEV_PREDICTIONS)


def madelung_subshells(max_n_plus_l: int = 8) -> list[tuple[int, int, int]]:
    """Generate subshells ``(n, l, capacity)`` ordered strictly by Madelung ``(n + l, n)``.

    Args:
        max_n_plus_l: Maximum value of ``n + l`` (``8`` covers through ``Z = 120``).

    Returns:
        List of ``(n, l, 2*(2*l + 1))`` tuples in exact quantum filling order.
    """
    subshells: list[tuple[int, int, int]] = []
    for n_plus_l in range(1, max_n_plus_l + 1):
        for n in range(1, n_plus_l + 1):
            l_val = n_plus_l - n
            if 0 <= l_val < n and l_val < len(_L_LETTERS):
                capacity = 2 * (2 * l_val + 1)
                subshells.append((n, l_val, capacity))
    return subshells


def electron_configuration(z: int) -> list[tuple[str, int]]:
    """Compute the exact ideal Madelung electron configuration for atomic number ``z``.

    Args:
        z: Atomic number ``1 <= z <= 120``.

    Returns:
        List of ``(subshell_label, electron_count)`` pairs such as ``[("1s", 2), ("2s", 2)]``.

    Raises:
        ValueError: If ``z`` lies outside ``[1, 120]``.
    """
    if z < 1 or z > 120:
        raise ValueError(f"Atomic number z must lie in [1, 120], got {z}")
    remaining = z
    config: list[tuple[str, int]] = []
    for n, l_val, cap in madelung_subshells(max_n_plus_l=8):
        if remaining <= 0:
            break
        take = min(remaining, cap)
        config.append((f"{n}{_L_LETTERS[l_val]}", take))
        remaining -= take
    return config


def janet_coordinates(z: int) -> JanetCell:
    """Compute Charles Janet's (1928) exact Left-Step periodic coordinates for atomic number ``z``.

    Janet rows correspond directly to constant ``n + l`` (so Helium sits above Beryllium in
    the ``s`` block on the far right, giving exact dyad period lengths ``2, 2, 8, 8, 18, 18,
    32, 32 = 2k²`` across 32 columns arranged ``f (1-14) | d (15-24) | p (25-30) | s (31-32)``).

    Args:
        z: Atomic number ``1 <= z <= 120``.

    Returns:
        Exact :class:`JanetCell` coordinate.

    Raises:
        ValueError: If ``z`` lies outside ``[1, 120]``.
    """
    if z < 1 or z > 120:
        raise ValueError(f"Atomic number z must lie in [1, 120], got {z}")
    block_start = {"f": 1, "d": 15, "p": 25, "s": 31}
    remaining = z
    for n, l_val, cap in madelung_subshells(max_n_plus_l=8):
        if remaining <= cap:
            block = _L_LETTERS[l_val]
            col = block_start[block] + (remaining - 1)
            return JanetCell(
                z=z,
                period=n + l_val,
                column=col,
                n=n,
                l=l_val,
                block=block,
                subshell=f"{n}{block}",
            )
        remaining -= cap
    raise ValueError(f"Unreachable atomic number {z}")


def janet_period_lengths(max_period: int = 8) -> tuple[int, ...]:
    """Return exact Janet dyad period capacities ``2 * ((p + 1) // 2)**2`` for periods ``1..N``.

    Args:
        max_period: Number of periods to compute (default ``8``).

    Returns:
        Tuple of exact integer period capacities (e.g. ``(2, 2, 8, 8, 18, 18, 32, 32)``).
    """
    return tuple(2 * (((p + 1) // 2) ** 2) for p in range(1, max_period + 1))


def telluric_helix_point(z: int, turns_per_period: float = 1.0) -> tuple[float, float, float]:
    """Compute 3D cylindrical coordinates inspired by Béguyer de Chancourtois's *Vis Tellurique*.

    Args:
        z: Atomic number ``1 <= z <= 118``.
        turns_per_period: Angular turns per Janet quantum period.

    Returns:
        ``(x, y, height)`` 3D coordinates placing homologous quantum columns along vertical lines.
    """
    cell = janet_coordinates(z)
    theta = (2.0 * math.pi * turns_per_period) * ((cell.column - 1) / 32.0)
    radius = 1.0 + 0.12 * cell.period
    height = float(cell.period) + ((cell.column - 1) / 32.0)
    return (
        round(radius * math.cos(theta), 6),
        round(radius * math.sin(theta), 6),
        round(height, 6),
    )


def render_janet_periodic_svg() -> str:
    """Render all 118 elements in Charles Janet's (1928) Left-Step Quantum Periodic Table SVG.

    Returns:
        XML-valid standalone theme-safe SVG string.
    """
    width = 1120
    height = 420
    cell_w = 32
    cell_h = 36
    x0 = 48
    y0 = 86

    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        'aria-label="Charles Janet 1928 Left-Step Quantum Periodic Table of 118 Elements">',
        "  <style>",
        "    .svg-bg { fill: #f8f6f1; }",
        "    .blk-s { fill: #e8c77b; stroke: #1d2430; stroke-width: 1; }",
        "    .blk-p { fill: #9ec5e8; stroke: #1d2430; stroke-width: 1; }",
        "    .blk-d { fill: #a7d7b8; stroke: #1d2430; stroke-width: 1; }",
        "    .blk-f { fill: #e2a9a9; stroke: #1d2430; stroke-width: 1; }",
        "    .title { font-family: Georgia, serif; fill: #1d2430; font-size: 18px; "
        "font-weight: bold; }",
        "    .sub { font-family: monospace; fill: #4a5568; font-size: 10.5px; }",
        "    .sym { font-family: monospace; fill: #1d2430; font-size: 11px; font-weight: bold; }",
        "    .num { font-family: monospace; fill: #1d2430; font-size: 8px; }",
        "    @media (prefers-color-scheme: dark) {",
        "      .svg-bg { fill: #12151c; }",
        "      .blk-s { fill: #7c5b16; stroke: #e5dec9; }",
        "      .blk-p { fill: #1e4b73; stroke: #e5dec9; }",
        "      .blk-d { fill: #1e5938; stroke: #e5dec9; }",
        "      .blk-f { fill: #6e2929; stroke: #e5dec9; }",
        "      .title, .sym, .num { fill: #f0eadc; }",
        "      .sub { fill: #a7b3c6; }",
        "    }",
        "  </style>",
        f'  <rect class="svg-bg" x="0" y="0" width="{width}" height="{height}"/>',
        '  <text class="title" x="560" y="32" text-anchor="middle">'
        "Periodic Order of the Elements — Charles Janet (1928) Left-Step Quantum Lattice</text>",
        '  <text class="sub" x="560" y="52" text-anchor="middle">'
        "Exact Madelung (n + l, n) Shell Order · Period Lengths = 2, 2, 8, 8, 18, 18, 32, 32 "
        "(2k²) · Blocks: f (14) | d (10) | p (6) | s (2)</text>",
        '  <g id="janet-blocks">',
    ]

    for elem in ELEMENTS_118:
        jc = janet_coordinates(elem.z)
        cx = x0 + (jc.column - 1) * cell_w
        cy = y0 + (jc.period - 1) * cell_h
        lines.append(
            f'    <rect class="blk-{jc.block}" x="{cx}" y="{cy}" '
            f'width="{cell_w}" height="{cell_h}"/>'
        )
        lines.append(f'    <text class="num" x="{cx + 3}" y="{cy + 10}">{elem.z}</text>')
        lines.append(
            f'    <text class="sym" x="{cx + cell_w / 2:.1f}" y="{cy + 26}" '
            f'text-anchor="middle">{escape(elem.symbol)}</text>'
        )

    for period in range(1, 9):
        py = y0 + (period - 1) * cell_h + 22
        cap = 2 * (((period + 1) // 2) ** 2)
        lines.append(
            f'    <text class="sub" x="24" y="{py}" text-anchor="middle">n+l={period}</text>'
        )
        lines.append(
            f'    <text class="sub" x="{x0 + 32 * cell_w + 18}" y="{py}" '
            f'text-anchor="middle">{cap}</text>'
        )

    lines.extend(
        [
            "  </g>",
            '  <text class="sub" x="560" y="398" text-anchor="middle">'
            "f-block (cols 1–14) · d-block (cols 15–24) · p-block (cols 25–30) · "
            "s-block including He above Be (cols 31–32)</text>",
            "</svg>",
        ]
    )
    return "\n".join(lines) + "\n"


def render_iupac_periodic_svg() -> str:
    """Render all 118 elements in IUPAC 18-column layout highlighting Mendeleev's predicted gaps.

    Returns:
        XML-valid standalone theme-safe SVG string.
    """
    width = 980
    height = 520
    cell_w = 48
    cell_h = 40
    x0 = 58
    y0 = 84

    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        'aria-label="IUPAC 18-Column Periodic Table Highlighting Mendeleev 1871 Predictions">',
        "  <style>",
        "    .svg-bg { fill: #f8f6f1; }",
        "    .cell { fill: #efeae0; stroke: #1d2430; stroke-width: 1; }",
        "    .eka { fill: #e8c77b; stroke: #8b3a3a; stroke-width: 2; }",
        "    .title { font-family: Georgia, serif; fill: #1d2430; font-size: 18px; "
        "font-weight: bold; }",
        "    .sub { font-family: monospace; fill: #4a5568; font-size: 10.5px; }",
        "    .sym { font-family: monospace; fill: #1d2430; font-size: 12px; font-weight: bold; }",
        "    .num { font-family: monospace; fill: #1d2430; font-size: 8.5px; }",
        "    @media (prefers-color-scheme: dark) {",
        "      .svg-bg { fill: #12151c; }",
        "      .cell { fill: #1f2533; stroke: #9fb0c8; }",
        "      .eka { fill: #8c6416; stroke: #f5c242; }",
        "      .title, .sym, .num { fill: #f0eadc; }",
        "      .sub { fill: #a7b3c6; }",
        "    }",
        "  </style>",
        f'  <rect class="svg-bg" x="0" y="0" width="{width}" height="{height}"/>',
        '  <text class="title" x="490" y="34" text-anchor="middle">'
        "Periodic Table of Elements — Mendeleev (1869/1871) to IUPAC 118</text>",
        '  <text class="sub" x="490" y="54" text-anchor="middle">'
        "Highlighted in Gold: Mendeleev's Famous Blank-Slot Predictions "
        "(Sc · Ga · Ge · Tc)</text>",
        '  <g id="iupac-grid">',
    ]

    for elem in ELEMENTS_118:
        if elem.iupac_group > 0:
            col = elem.iupac_group - 1
            row = elem.iupac_period - 1
            cx = x0 + col * cell_w
            cy = y0 + row * cell_h
        elif 57 <= elem.z <= 70:
            cx = x0 + (elem.z - 57 + 2) * cell_w
            cy = y0 + 7 * cell_h + 18
        else:
            cx = x0 + (elem.z - 89 + 2) * cell_w
            cy = y0 + 8 * cell_h + 18

        cls = "eka" if elem.z in _PREDICTED_Z else "cell"
        lines.append(
            f'    <rect class="{cls}" x="{cx}" y="{cy}" width="{cell_w}" height="{cell_h}"/>'
        )
        lines.append(f'    <text class="num" x="{cx + 4}" y="{cy + 11}">{elem.z}</text>')
        lines.append(
            f'    <text class="sym" x="{cx + cell_w / 2:.1f}" y="{cy + 28}" '
            f'text-anchor="middle">{escape(elem.symbol)}</text>'
        )

    lines.extend(
        [
            "  </g>",
            '  <text class="sub" x="490" y="502" text-anchor="middle">'
            "Sc (Eka-boron, 1879) · Ga (Eka-aluminium, 1875) · Ge (Eka-silicon, 1886) · "
            "Tc (Eka-manganese, 1937)</text>",
            "</svg>",
        ]
    )
    return "\n".join(lines) + "\n"
