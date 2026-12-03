"""Executable library & information order engines (LCC/Mount Angel, Dewey 1876, PMEST, SKOS)."""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from fractions import Fraction
from typing import Any
from xml.sax.saxutils import escape

__all__ = [
    "DEWEY_1876_CLASSES",
    "KNOWLEDGE_CONCORDANCE",
    "LCC_MAIN_CLASSES",
    "LCC_SUBCLASSES",
    "MOUNT_ANGEL_SHELF_MAP",
    "ConcordanceRow",
    "LCCCallNumber",
    "LCCClassSpec",
    "MountAngelShelfZone",
    "PMESTFacetFormula",
    "export_skos_jsonld",
    "parse_lcc_call_number",
    "render_information_orders_svg",
]

_LCC_CALL_RE = re.compile(
    r"^(?P<letters>[A-Z]{1,3})\s*"
    r"(?P<number>\d+(?:\.\d+)?)\s*"
    r"(?:\.(?P<c1>[A-Z]\d+))?\s*"
    r"(?P<c2>[A-Z]\d+)?\s*"
    r"(?P<year>\d{4})?$"
)


@dataclass(frozen=True, slots=True)
class LCCClassSpec:
    """Descriptor for a Library of Congress Classification main class or subclass."""

    code: str
    title: str
    scope: str


@dataclass(frozen=True, slots=True)
class LCCCallNumber:
    """Parsed Library of Congress call number with canonical shelf-order sort key.

    Note that LCC class numbers sort numerically (``NA2515`` before ``NA2810``), whereas
    Cutter extensions sort as decimal fractions (``.V5`` = ``0.5`` before ``.V52`` = ``0.52``).
    """

    class_letters: str
    class_number: Fraction
    cutter_1: str = ""
    cutter_2: str = ""
    year: str = ""

    @property
    def canonical(self) -> str:
        """Format call number in canonical Library of Congress notation."""
        num_str = (
            str(self.class_number.numerator)
            if self.class_number.denominator == 1
            else str(float(self.class_number)).rstrip("0").rstrip(".")
        )
        parts = [f"{self.class_letters}{num_str}"]
        if self.cutter_1:
            parts.append(f".{self.cutter_1}")
        if self.cutter_2:
            parts.append(self.cutter_2)
        if self.year:
            parts.append(self.year)
        return " ".join(parts)

    @property
    def shelf_sort_key(self) -> tuple[str, Fraction, str, str, str]:
        """Return deterministic shelf-filing sort key matching LCC catalog rules."""
        return (
            self.class_letters,
            self.class_number,
            self.cutter_1,
            self.cutter_2,
            self.year,
        )


@dataclass(frozen=True, slots=True)
class MountAngelShelfZone:
    """Architectural-bibliographic zone linking Alvar Aalto's Mount Angel Abbey Library to LCC."""

    level_name: str
    elevation_ft: str
    stack_furniture: str
    lcc_classes: tuple[str, ...]
    collection_focus: str
    daylight_character: str


@dataclass(frozen=True, slots=True)
class PMESTFacetFormula:
    """S. R. Ranganathan's five fundamental facets synthesized into Colon Classification notation.

    Canonical punctuation sequence: ``BasicClass [P] ; [M] : [E] . [S] ' [T]``.
    """

    basic_class: str
    personality: str = ""
    matter: str = ""
    energy: str = ""
    space: str = ""
    time: str = ""

    @property
    def colon_notation(self) -> str:
        """Synthesize canonical Ranganathan Colon Classification string."""
        out = self.basic_class.strip()
        if self.personality:
            out += f",{self.personality.strip()}"
        if self.matter:
            out += f";{self.matter.strip()}"
        if self.energy:
            out += f":{self.energy.strip()}"
        if self.space:
            out += f".{self.space.strip()}"
        if self.time:
            out += f"'{self.time.strip()}"
        return out

    def to_dict(self) -> dict[str, str]:
        """Serialize facet values alongside synthesized colon notation.

        Returns:
            Dictionary of PMEST facets and synthesized string.
        """
        data = asdict(self)
        data["colon_notation"] = self.colon_notation
        return data


@dataclass(frozen=True, slots=True)
class ConcordanceRow:
    """Cross-classification concordance aligning one domain across six historic orders."""

    domain: str
    lcc: str
    dewey_1876: str
    udc: str
    ranganathan_pmest: str
    diderot_1751: str
    wurman_latch: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize this concordance row to a dictionary.

        Returns:
            Dictionary mapping each classification order to its notation.
        """
        return asdict(self)


# Complete 21 Main Classes of the Library of Congress Classification (US public domain).
LCC_MAIN_CLASSES: tuple[LCCClassSpec, ...] = (
    LCCClassSpec("A", "General Works", "Encyclopedias, dictionaries, indexes, academies"),
    LCCClassSpec(
        "B",
        "Philosophy, Psychology, Religion",
        "Logic, metaphysics, theology, BX monastic",
    ),
    LCCClassSpec("C", "Auxiliary Sciences of History", "Chronology, archaeology, archives"),
    LCCClassSpec("D", "World History", "Ancient, medieval, and modern history outside Americas"),
    LCCClassSpec("E", "History of the Americas (General & US)", "General American and US history"),
    LCCClassSpec("F", "History of the Americas (Local)", "US local, Canada, Latin America"),
    LCCClassSpec("G", "Geography, Anthropology, Recreation", "Cartography, atlases, folklore"),
    LCCClassSpec("H", "Social Sciences", "Economics, sociology, urban communities"),
    LCCClassSpec("J", "Political Science", "Constitutional history, civic institutions"),
    LCCClassSpec("K", "Law", "Jurisprudence, canon law, building ordinances"),
    LCCClassSpec("L", "Education", "Theory of education, universities, libraries in pedagogy"),
    LCCClassSpec("M", "Music", "Scores, music theory, harmonics, counterpoint"),
    LCCClassSpec("N", "Fine Arts", "Visual arts, NA Architecture, ornament, design"),
    LCCClassSpec("P", "Language and Literature", "Philology, linguistics, classical literature"),
    LCCClassSpec("Q", "Science", "QA Mathematics, physics, astronomy, natural history"),
    LCCClassSpec("R", "Medicine", "Anatomy, physiology, homeostatic medicine"),
    LCCClassSpec("S", "Agriculture", "Plant culture, forestry, landscape ecology"),
    LCCClassSpec("T", "Technology", "TH Building construction, engineering, fabrication"),
    LCCClassSpec("U", "Military Science", "Fortification, strategy, logistics"),
    LCCClassSpec("V", "Naval Science", "Navigation, ship architecture"),
    LCCClassSpec(
        "Z",
        "Bibliography, Library Science & Information",
        "Classification, catalogs, books",
    ),
)


LCC_SUBCLASSES: dict[str, str] = {
    "B": "Philosophy (General)",
    "BC": "Logic",
    "BD": "Speculative Philosophy (Ontology, Epistemology)",
    "BX": "Christian Denominations (BX3001–3056 Benedictines & Monastic Orders)",
    "ML": "Literature on Music (Tuning, Counterpoint, Acoustics)",
    "MT": "Instruction and Study of Music",
    "NA": "Architecture (NA2515 Classical Treatises; NA2810–2817 Orders of Architecture)",
    "NK": "Decorative Arts & Ornament (Owen Jones)",
    "QA": "Mathematics (QA440–699 Geometry; QA451 Euclid's Elements)",
    "TH": "Building Construction (Specifications, Codes, Structures, HVAC)",
    "Z": "Books, Bibliography, Library Science (Z696–697 Classification Systems)",
}


# Mount Angel Abbey Library (Alvar Aalto, 1970) uses Library of Congress Classification.
MOUNT_ANGEL_SHELF_MAP: tuple[MountAngelShelfZone, ...] = (
    MountAngelShelfZone(
        level_name="Main Entry & Control Level",
        elevation_ft="0'-0\"",
        stack_furniture="Circulation desk, exhibition cases & periodical reading fan",
        lcc_classes=("A", "Z"),
        collection_focus="General reference, Abbey rare-book exhibitions, and bibliography",
        daylight_character="North-facing curved clerestory scoop illuminating the reading well",
    ),
    MountAngelShelfZone(
        level_name="Mezzanine Reference Gallery",
        elevation_ft="-5'-4\"",
        stack_furniture="Aalto 3-shelf birch reference bookwalls ringing the reading well",
        lcc_classes=("B", "BX", "NA"),
        collection_focus="Monastic theology, philosophy, liturgy, and architectural reference",
        daylight_character="Indirect balanced skylight across the cantilevered semicircular rim",
    ),
    MountAngelShelfZone(
        level_name="Level 2 — Upper General Stacks",
        elevation_ft="-14'-0\"",
        stack_furniture="Aalto 6-shelf full-height radial birch stacks & study carrels",
        lcc_classes=("B–F", "M", "N", "P"),
        collection_focus=(
            "History, theology, sacred music (M), fine arts & architecture (NA), literature"
        ),
        daylight_character="Continuous north bluff window bay overlooking the Willamette Valley",
    ),
    MountAngelShelfZone(
        level_name="Level 1 — Lower Stacks & Rare/Archival Vaults",
        elevation_ft="-28'-6\"",
        stack_furniture="Full-height stacks, folio tables & archival rare-book storage",
        lcc_classes=("G–L", "Q", "QA", "T", "TH", "Z"),
        collection_focus="Sciences, geometry (QA), technology/construction (TH), and rare folios",
        daylight_character="Quiet sheltered bluff-side terrace light and controlled archive vaults",
    ),
)


# Melvil Dewey's original 1876 Amherst first-edition ten main classes.
DEWEY_1876_CLASSES: dict[str, str] = {
    "000": "General Works (Bibliography, Polygraphy, Encyclopedias)",
    "100": "Philosophy (Metaphysics, Logic, Ethics)",
    "200": "Theology (Natural Theology, Bible, Ecclesiastical History)",
    "300": "Sociology (Statistics, Political Economy, Law, Education)",
    "400": "Philology (Comparative Linguistics, Classical & Modern Languages)",
    "500": "Natural Science (Mathematics 510, Astronomy 520, Geometry 513)",
    "600": "Useful Arts (Engineering 620, Building 690)",
    "700": "Fine Arts (Architecture 720, Drawing 740, Music 780)",
    "800": "Literature (Rhetoric, Poetry, Drama, Classics)",
    "900": "History (Geography, Biography, Ancient & Modern History)",
}


KNOWLEDGE_CONCORDANCE: tuple[ConcordanceRow, ...] = (
    ConcordanceRow(
        domain="Classical Architectural Orders (Vignola / Vitruvius)",
        lcc="NA2810–NA2817",
        dewey_1876="729.32 (Architecture — Orders)",
        udc="72.012.3:729.32",
        ranganathan_pmest="NA,4;stone:proportion.Italy'J62",
        diderot_1751="Imagination → Poésie → Architecture Civile",
        wurman_latch="Category / Hierarchy (Modular Proportion)",
    ),
    ConcordanceRow(
        domain="Building Construction & Specifications (SfB / IFC / Fabrica)",
        lcc="TH425–TH2031",
        dewey_1876="690–692 (Building — Plans & Specifications)",
        udc="69.001.3(083.7)",
        ranganathan_pmest="D3,1;concrete:specification.US'N63",
        diderot_1751="Mémoire → Histoire Naturelle → Arts & Métiers",
        wurman_latch="Category / Hierarchy (Trade & Element)",
    ),
    ConcordanceRow(
        domain="Library Classification & Organization (LCC / Dewey / PMEST)",
        lcc="Z696–Z697",
        dewey_1876="025.4 (Library Economy — Classification)",
        udc="025.44/.45",
        ranganathan_pmest="2,51;knowledge:classification.World'N33",
        diderot_1751="Raison → Logique → Art de Retenir / Ordre",
        wurman_latch="Category / Alphabet / Hierarchy",
    ),
    ConcordanceRow(
        domain="Euclidean & Symbolic Geometry (geometor)",
        lcc="QA440–QA485",
        dewey_1876="513 (Pure Geometry)",
        udc="514.112",
        ranganathan_pmest="B6,2;conic:construction.Alexandria'C",
        diderot_1751="Raison → Mathématiques Pures → Géométrie",
        wurman_latch="Hierarchy (Axiomatic Deduction)",
    ),
    ConcordanceRow(
        domain="Benedictine Monastic Order & Abbey Libraries (Mount Angel)",
        lcc="BX3001–BX3056 / Z679",
        dewey_1876="271.1 / 727.8",
        udc="27-789.22:027.7",
        ranganathan_pmest="Q62,67;liturgy:architecture.Oregon'N70",
        diderot_1751="Mémoire → Histoire Ecclésiastique",
        wurman_latch="Location / Time / Category",
    ),
    ConcordanceRow(
        domain="Hypertext, Purple Numbers & Orthogonal Hypergraphs (PHOTON)",
        lcc="QA76.76.H94 / Z699",
        dewey_1876="005.75 / 025.04 (Modern Extension)",
        udc="004.65:002",
        ranganathan_pmest="2:55;hypergraph:transclusion.US'N62",
        diderot_1751="Raison → Logique → Art de Communiquer (Renvois)",
        wurman_latch="Category / Time / Hierarchy (Multi-Axis)",
    ),
)


def parse_lcc_call_number(raw: str) -> LCCCallNumber:
    """Parse a Library of Congress call number string into exact sortable components.

    Args:
        raw: Call number string such as ``"NA2810 .V5 1562"`` or ``"QA451 .H4 1926"``.

    Returns:
        Parsed :class:`LCCCallNumber` instance.

    Raises:
        ValueError: If ``raw`` does not match valid LCC call-number syntax.
    """
    cleaned = raw.strip()
    match = _LCC_CALL_RE.match(cleaned)
    if not match:
        raise ValueError(f"Invalid Library of Congress call number: {raw!r}")
    return LCCCallNumber(
        class_letters=match.group("letters"),
        class_number=Fraction(match.group("number")),
        cutter_1=match.group("c1") or "",
        cutter_2=match.group("c2") or "",
        year=match.group("year") or "",
    )


def export_skos_jsonld() -> dict[str, Any]:
    """Export the cross-classification concordance as a W3C SKOS JSON-LD ConceptScheme.

    Returns:
        JSON-LD dictionary conforming to W3C SKOS ``ConceptScheme`` vocabulary.
    """
    concepts: list[dict[str, Any]] = []
    for idx, row in enumerate(KNOWLEDGE_CONCORDANCE, start=1):
        concepts.append(
            {
                "@id": f"urn:photon:orders:concept:{idx}",
                "@type": "skos:Concept",
                "skos:prefLabel": row.domain,
                "skos:notation": [
                    {"@type": "urn:lcc", "@value": row.lcc},
                    {"@type": "urn:ddc1876", "@value": row.dewey_1876},
                    {"@type": "urn:udc", "@value": row.udc},
                    {"@type": "urn:pmest", "@value": row.ranganathan_pmest},
                ],
                "skos:scopeNote": f"Diderot (1751): {row.diderot_1751} | LATCH: {row.wurman_latch}",
            }
        )
    return {
        "@context": {
            "skos": "http://www.w3.org/2004/02/skos/core#",
        },
        "@id": "urn:photon:orders:scheme:cross-orders",
        "@type": "skos:ConceptScheme",
        "skos:prefLabel": "PHOTON Information & Library Orders Concordance",
        "skos:hasTopConcept": concepts,
    }


def render_information_orders_svg() -> str:
    """Render a standalone theme-safe SVG contrasting Tree, Facet, and Hypergraph orders.

    Returns:
        XML-valid SVG document string.
    """
    width = 960
    height = 500
    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        'aria-label="Comparison of Tree, Faceted PMEST, and Hypergraph Information Orders">',
        "  <style>",
        "    .svg-bg { fill: #f8f6f1; }",
        "    .panel { fill: #efeae0; stroke: #2b5b84; stroke-width: 1.3; rx: 8; }",
        "    .node { fill: #ffffff; stroke: #1d2430; stroke-width: 1.2; rx: 4; }",
        "    .accent { fill: #b8860b; stroke: #1d2430; stroke-width: 1.2; rx: 4; }",
        "    .edge { stroke: #4a5568; stroke-width: 1.3; fill: none; }",
        "    .title { font-family: Georgia, serif; fill: #1d2430; font-size: 18px; "
        "font-weight: bold; }",
        "    .head { font-family: Georgia, serif; fill: #1d2430; font-size: 14px; "
        "font-weight: bold; }",
        "    .txt { font-family: monospace; fill: #1d2430; font-size: 11px; }",
        "    .sub { font-family: monospace; fill: #4a5568; font-size: 10.5px; }",
        "    .inv { font-family: monospace; fill: #ffffff; font-size: 11px; font-weight: bold; }",
        "    @media (prefers-color-scheme: dark) {",
        "      .svg-bg { fill: #12151c; }",
        "      .panel { fill: #1a1f2b; stroke: #63a4ff; }",
        "      .node { fill: #252c3b; stroke: #e5dec9; }",
        "      .accent { fill: #c9921a; stroke: #f0eadc; }",
        "      .edge { stroke: #9fb0c8; }",
        "      .title, .head, .txt { fill: #f0eadc; }",
        "      .sub { fill: #a7b3c6; }",
        "      .inv { fill: #12151c; }",
        "    }",
        "  </style>",
        f'  <rect class="svg-bg" x="0" y="0" width="{width}" height="{height}"/>',
        '  <text class="title" x="480" y="34" text-anchor="middle">'
        "Three Structural Morphologies of Information &amp; Library Orders</text>",
        '  <text class="sub" x="480" y="54" text-anchor="middle">'
        "Enumerative Shelf Trees (LCC / Dewey) · Faceted Lattices (PMEST / SfB) · "
        "Orthogonal Hypergraphs (Engelbart / Nelson)</text>",
        # Panel 1: Enumerative Tree (LCC / Mount Angel)
        '  <g id="order-tree-lcc">',
        '    <rect class="panel" x="28" y="76" width="286" height="394"/>',
        '    <text class="head" x="171" y="104" text-anchor="middle">'
        "1. Enumerative Tree (LCC)</text>",
        '    <text class="sub" x="171" y="122" text-anchor="middle">'
        "Mount Angel Abbey Library · A–Z</text>",
        '    <rect class="accent" x="101" y="142" width="140" height="30"/>',
        '    <text class="inv" x="171" y="161" text-anchor="middle">LCC Universe (A–Z)</text>',
        '    <line class="edge" x1="171" y1="172" x2="86" y2="210"/>',
        '    <line class="edge" x1="171" y1="172" x2="171" y2="210"/>',
        '    <line class="edge" x1="171" y1="172" x2="256" y2="210"/>',
        '    <rect class="node" x="46" y="210" width="80" height="30"/>',
        '    <text class="txt" x="86" y="229" text-anchor="middle">BX Monastic</text>',
        '    <rect class="node" x="131" y="210" width="80" height="30"/>',
        '    <text class="txt" x="171" y="229" text-anchor="middle">NA Arch.</text>',
        '    <rect class="node" x="216" y="210" width="80" height="30"/>',
        '    <text class="txt" x="256" y="229" text-anchor="middle">QA Geom.</text>',
        '    <line class="edge" x1="171" y1="240" x2="171" y2="278"/>',
        '    <rect class="node" x="76" y="278" width="190" height="32"/>',
        '    <text class="txt" x="171" y="298" text-anchor="middle">'
        "NA2810 .V5 1562 (Vignola)</text>",
        '    <line class="edge" x1="171" y1="310" x2="171" y2="348"/>',
        '    <rect class="node" x="56" y="348" width="230" height="44"/>',
        '    <text class="txt" x="171" y="366" text-anchor="middle">'
        "Linear Shelf Order (1D)</text>",
        '    <text class="sub" x="171" y="382" text-anchor="middle">'
        "Every physical book sits at 1 locus</text>",
        '    <text class="sub" x="171" y="424" text-anchor="middle">'
        "Dewey 1876 · Cutter · LCC · Linnaeus</text>",
        '    <text class="sub" x="171" y="442" text-anchor="middle">'
        "Porphyry · Bacon · Diderot (1751)</text>",
        "  </g>",
        # Panel 2: Faceted Lattice (Ranganathan PMEST / SfB / OmniClass)
        '  <g id="order-facet-pmest">',
        '    <rect class="panel" x="337" y="76" width="286" height="394"/>',
        '    <text class="head" x="480" y="104" text-anchor="middle">'
        "2. Faceted Synthesis (PMEST)</text>",
        '    <text class="sub" x="480" y="122" text-anchor="middle">'
        "Ranganathan · UDC · SfB · OmniClass</text>",
    ]

    facets = [
        ("P · Personality", "NA,4 (Column Order)", 144),
        ("M · Matter", ";stone / timber", 190),
        ("E · Energy", ":proportion / detail", 236),
        ("S · Space", ".Italy / Oregon", 282),
        ("T · Time", "'1562 / 1970", 328),
    ]
    for label, val, y in facets:
        lines.append(f'    <rect class="node" x="358" y="{y}" width="244" height="34"/>')
        lines.append(
            f'    <text class="txt" x="370" y="{y + 21}">{escape(label)}: {escape(val)}</text>'
        )
    lines.extend(
        [
            '    <rect class="accent" x="358" y="378" width="244" height="34"/>',
            '    <text class="inv" x="480" y="399" text-anchor="middle">'
            "NA,4;stone:proportion.Italy'J62</text>",
            '    <text class="sub" x="480" y="434" text-anchor="middle">'
            "Orthogonal facets synthesized on demand</text>",
            '    <text class="sub" x="480" y="450" text-anchor="middle">'
            "Direct bridge: Library PMEST ↔ Building SfB</text>",
            "  </g>",
            # Panel 3: Hypergraph & Holarchy (Engelbart / Nelson / Koestler)
            '  <g id="order-hypergraph">',
            '    <rect class="panel" x="646" y="76" width="286" height="394"/>',
            '    <text class="head" x="789" y="104" text-anchor="middle">'
            "3. Hypergraph &amp; Holarchy</text>",
            '    <text class="sub" x="789" y="122" text-anchor="middle">'
            "Simon · Koestler · Engelbart · Nelson</text>",
            '    <line class="edge" x1="704" y1="226" x2="874" y2="226"/>',
            '    <line class="edge" x1="789" y1="150" x2="789" y2="310"/>',
            '    <line class="edge" x1="712" y1="168" x2="866" y2="292"/>',
            '    <rect class="accent" x="734" y="206" width="110" height="40"/>',
            '    <text class="inv" x="789" y="230" text-anchor="middle">Holon / Cell</text>',
            '    <rect class="node" x="739" y="140" width="100" height="28"/>',
            '    <text class="txt" x="789" y="158" text-anchor="middle">d.hierarchy</text>',
            '    <rect class="node" x="739" y="294" width="100" height="28"/>',
            '    <text class="txt" x="789" y="312" text-anchor="middle">d.parts</text>',
            '    <rect class="node" x="660" y="212" width="66" height="28"/>',
            '    <text class="txt" x="693" y="230" text-anchor="middle">d.time</text>',
            '    <rect class="node" x="852" y="212" width="66" height="28"/>',
            '    <text class="txt" x="885" y="230" text-anchor="middle">d.cite</text>',
            '    <rect class="node" x="676" y="348" width="226" height="44"/>',
            '    <text class="txt" x="789" y="366" text-anchor="middle">'
            "Multi-Axis Transclusion</text>",
            '    <text class="sub" x="789" y="382" text-anchor="middle">'
            "No forced single-parent filing</text>",
            '    <text class="sub" x="789" y="424" text-anchor="middle">'
            "Purple Numbers [1a1] · zzstructure</text>",
            '    <text class="sub" x="789" y="442" text-anchor="middle">'
            "W3C SKOS · InterSphinx · Holonica</text>",
            "  </g>",
            "</svg>",
        ]
    )
    return "\n".join(lines) + "\n"
