"""Classification of Nature models: Linnaeus (1735) and modern 3-domain cladistics."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any
from xml.sax.saxutils import escape

__all__ = [
    "LINNAEUS_1735_KINGDOMS",
    "TAXONOMIC_RANKS",
    "WOESE_DOMAINS",
    "KingdomSpec",
    "TaxonNode",
    "export_propagate_taxonomy",
    "render_nature_taxonomy_svg",
]


@dataclass(frozen=True, slots=True)
class KingdomSpec:
    """One of Carl Linnaeus's three kingdoms from *Systema Naturae* (Leiden, 1735)."""

    latin_name: str
    english_name: str
    linnaean_aphorism: str
    classes: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class TaxonNode:
    """Ranked biological organism record bridging Linnaean hierarchy to ``phi-WORKS/propagate``."""

    binomial: str
    common_name: str
    domain: str
    kingdom: str
    phylum_or_division: str
    taxonomic_class: str
    order: str
    family: str
    linnaeus_1735_class: str
    habitat_zone: int

    def to_dict(self) -> dict[str, Any]:
        """Serialize taxon record to a JSON-compatible dictionary.

        Returns:
            Dictionary of all taxonomic ranks and habitat stewardship metadata.
        """
        return asdict(self)


TAXONOMIC_RANKS: tuple[str, ...] = (
    "Domain",
    "Kingdom",
    "Phylum / Division",
    "Class",
    "Order",
    "Family",
    "Genus",
    "Species",
)


# Carl Linnaeus, Systema Naturae (Leiden, 1735): 12-folio broadsheet classification.
# Famous aphorism: "Lapides crescunt. Vegetabilia crescunt & vivunt.
# Animalia crescunt, vivunt & sentiunt."
LINNAEUS_1735_KINGDOMS: tuple[KingdomSpec, ...] = (
    KingdomSpec(
        latin_name="Regnum Lapideum",
        english_name="Mineral Kingdom",
        linnaean_aphorism="Lapides crescunt (Stones grow)",
        classes=("Petrae (Rocks)", "Minerae (Minerals & Ores)", "Fossilia (Fossils & Concretions)"),
    ),
    KingdomSpec(
        latin_name="Regnum Vegetabile",
        english_name="Plant Kingdom (24 Sexual Classes)",
        linnaean_aphorism="Vegetabilia crescunt & vivunt (Plants grow and live)",
        classes=(
            "Monandria",
            "Diandria",
            "Triandria",
            "Tetrandria",
            "Pentandria",
            "Hexandria",
            "Heptandria",
            "Octandria",
            "Enneandria",
            "Decandria",
            "Dodecandria",
            "Icosandria",
            "Polyandria",
            "Didynamia",
            "Tetradynamia",
            "Monadelphia",
            "Diadelphia",
            "Polyadelphia",
            "Syngenesia",
            "Gynandria",
            "Monoecia",
            "Dioecia",
            "Polygamia",
            "Cryptogamia",
        ),
    ),
    KingdomSpec(
        latin_name="Regnum Animale",
        english_name="Animal Kingdom (6 Classes)",
        linnaean_aphorism="Animalia crescunt, vivunt & sentiunt (Animals grow, live, and sense)",
        classes=(
            "Quadrupedia",
            "Aves",
            "Amphibia",
            "Pisces",
            "Insecta",
            "Vermes",
        ),
    ),
)


# Carl Woese et al. (1977 / 1990) rRNA Three-Domain Tree of Life.
WOESE_DOMAINS: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    (
        "Bacteria",
        "Prokaryotic cells with peptidoglycan walls and ester-linked membrane lipids",
        ("Cyanobacteria", "Proteobacteria", "Actinomycetota", "Firmicutes"),
    ),
    (
        "Archaea",
        "Prokaryotic cells with ether-linked lipids and distinct RNA polymerase",
        ("Euryarchaeota", "TACK Superphylum", "Asgardarchaeota"),
    ),
    (
        "Eukarya",
        "Nucleated cells arising via endosymbiosis; multicellular kingdoms of life",
        ("Plantae", "Fungi", "Animalia", "Protista / SAR & Excavata"),
    ),
)


# Reference botanical & architectural species bridging Linnaeus 1735 -> phi-WORKS/propagate.
_REFERENCE_TAXA: tuple[TaxonNode, ...] = (
    TaxonNode(
        binomial="Pseudotsuga menziesii",
        common_name="Douglas-fir (Pacific Northwest Timber)",
        domain="Eukarya",
        kingdom="Plantae",
        phylum_or_division="Pinophyta",
        taxonomic_class="Pinopsida",
        order="Pinales",
        family="Pinaceae",
        linnaeus_1735_class="Monoecia",
        habitat_zone=4,
    ),
    TaxonNode(
        binomial="Betula pendula",
        common_name="Silver Birch (Alvar Aalto Mount Angel Shelving)",
        domain="Eukarya",
        kingdom="Plantae",
        phylum_or_division="Tracheophyta",
        taxonomic_class="Magnoliopsida",
        order="Fagales",
        family="Betulaceae",
        linnaeus_1735_class="Monoecia",
        habitat_zone=3,
    ),
    TaxonNode(
        binomial="Helianthus annuus",
        common_name="Common Sunflower (Fibonacci Phyllotaxis)",
        domain="Eukarya",
        kingdom="Plantae",
        phylum_or_division="Tracheophyta",
        taxonomic_class="Magnoliopsida",
        order="Asterales",
        family="Asteraceae",
        linnaeus_1735_class="Syngenesia",
        habitat_zone=1,
    ),
    TaxonNode(
        binomial="Acanthus mollis",
        common_name="Bear's Breeches (Corinthian Capital Foliage)",
        domain="Eukarya",
        kingdom="Plantae",
        phylum_or_division="Tracheophyta",
        taxonomic_class="Magnoliopsida",
        order="Lamiales",
        family="Acanthaceae",
        linnaeus_1735_class="Didynamia",
        habitat_zone=2,
    ),
    TaxonNode(
        binomial="Quercus garryana",
        common_name="Oregon White Oak (Willamette Valley Native)",
        domain="Eukarya",
        kingdom="Plantae",
        phylum_or_division="Tracheophyta",
        taxonomic_class="Magnoliopsida",
        order="Fagales",
        family="Fagaceae",
        linnaeus_1735_class="Monoecia",
        habitat_zone=4,
    ),
)


def export_propagate_taxonomy() -> dict[str, Any]:
    """Export ranked botanical taxonomy records consumable by ``phi-WORKS/propagate``.

    Returns:
        Dictionary with canonical ranks, Linnaean 1735 reference, and species records.
    """
    return {
        "schema": "photon.orders.nature.v1",
        "ranks": list(TAXONOMIC_RANKS),
        "taxa": [node.to_dict() for node in _REFERENCE_TAXA],
    }


def render_nature_taxonomy_svg() -> str:
    """Render a standalone theme-safe SVG contrasting Linnaeus (1735) with Woese's Three Domains.

    Returns:
        XML-valid SVG document string.
    """
    width = 960
    height = 500
    lines: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" '
        'aria-label="Classification of Nature: Linnaeus 1735 vs Woese Three Domains">',
        "  <style>",
        "    .svg-bg { fill: #f8f6f1; }",
        "    .panel { fill: #efeae0; stroke: #2e6f40; stroke-width: 1.3; rx: 8; }",
        "    .box { fill: #ffffff; stroke: #1d2430; stroke-width: 1.2; rx: 4; }",
        "    .root { fill: #2e6f40; stroke: #1d2430; stroke-width: 1.3; rx: 4; }",
        "    .accent { fill: #b8860b; stroke: #1d2430; stroke-width: 1.2; rx: 4; }",
        "    .edge { stroke: #4a5568; stroke-width: 1.4; fill: none; }",
        "    .title { font-family: Georgia, serif; fill: #1d2430; font-size: 18px; "
        "font-weight: bold; }",
        "    .head { font-family: Georgia, serif; fill: #1d2430; font-size: 14px; "
        "font-weight: bold; }",
        "    .txt { font-family: monospace; fill: #1d2430; font-size: 11px; }",
        "    .inv { font-family: monospace; fill: #ffffff; font-size: 11px; font-weight: bold; }",
        "    .sub { font-family: monospace; fill: #4a5568; font-size: 10px; }",
        "    @media (prefers-color-scheme: dark) {",
        "      .svg-bg { fill: #12151c; }",
        "      .panel { fill: #1a1f2b; stroke: #58b874; }",
        "      .box { fill: #252c3b; stroke: #f0eadc; }",
        "      .root { fill: #3b8a54; stroke: #f0eadc; }",
        "      .accent { fill: #c9921a; stroke: #f0eadc; }",
        "      .edge { stroke: #9fb0c8; }",
        "      .title, .head, .txt { fill: #f0eadc; }",
        "      .inv { fill: #12151c; }",
        "      .sub { fill: #a7b3c6; }",
        "    }",
        "  </style>",
        f'  <rect class="svg-bg" x="0" y="0" width="{width}" height="{height}"/>',
        '  <text class="title" x="480" y="34" text-anchor="middle">'
        "Classification of Nature — Linnaeus (1735) &amp; Modern Phylogenetic Order</text>",
        '  <text class="sub" x="480" y="54" text-anchor="middle">'
        "Nested Ranked Broadsheets (Regnum → Classis → Ordo → Genus → Species) ↔ "
        "Woese Three-Domain Cladistics</text>",
        # Left panel: Linnaeus 1735 Three Kingdoms
        '  <g id="linnaeus-1735">',
        '    <rect class="panel" x="28" y="76" width="440" height="394"/>',
        '    <text class="head" x="248" y="104" text-anchor="middle">'
        "1. Linnaeus Systema Naturae (Leiden, 1735)</text>",
        '    <text class="sub" x="248" y="122" text-anchor="middle">'
        "Three Kingdoms Across 12 Folio Broadsheets</text>",
        '    <rect class="root" x="158" y="138" width="180" height="28"/>',
        '    <text class="inv" x="248" y="156" text-anchor="middle">IMPERIUM NATURAE</text>',
    ]

    kingdom_cards = [
        ("Regnum Lapideum", "3 Classes: Petrae, Minerae, Fossilia", "Lapides crescunt", 190),
        (
            "Regnum Vegetabile",
            "24 Sexual Classes: Monandria … Cryptogamia",
            "Crescunt & vivunt",
            274,
        ),
        (
            "Regnum Animale",
            "6 Classes: Quadrupedia, Aves, Amphibia, Pisces, Insecta, Vermes",
            "Crescunt, vivunt & sentiunt",
            358,
        ),
    ]
    for title, desc, motto, y in kingdom_cards:
        lines.append(f'    <line class="edge" x1="248" y1="166" x2="248" y2="{y}"/>')
        lines.append(f'    <rect class="box" x="48" y="{y}" width="400" height="66"/>')
        lines.append(
            f'    <text class="txt" x="62" y="{y + 20}">{escape(title)} — {escape(motto)}</text>'
        )
        lines.append(f'    <text class="sub" x="62" y="{y + 42}">{escape(desc)}</text>')

    lines.extend(
        [
            '    <text class="sub" x="248" y="452" text-anchor="middle">'
            "Rank Ladder: Regnum → Classis → Ordo → Genus → Species</text>",
            "  </g>",
            # Right panel: Haeckel (1866) -> Woese (1990) Three Domains
            '  <g id="woese-domains">',
            '    <rect class="panel" x="492" y="76" width="440" height="394"/>',
            '    <text class="head" x="712" y="104" text-anchor="middle">'
            "2. Phylogenetic Tree of Life (Haeckel → Woese)</text>",
            '    <text class="sub" x="712" y="122" text-anchor="middle">'
            "LUCA Root Branching into Three Molecular Domains</text>",
            '    <rect class="accent" x="632" y="394" width="160" height="30"/>',
            '    <text class="inv" x="712" y="413" text-anchor="middle">LUCA (Common Root)</text>',
            '    <path class="edge" d="M 712 394 L 580 318 L 580 230"/>',
            '    <path class="edge" d="M 712 394 L 780 330 L 712 230"/>',
            '    <path class="edge" d="M 780 330 L 844 230"/>',
        ]
    )

    domain_boxes = [
        ("Bacteria", "Cyanobacteria · Proteobacteria", 514, 152),
        ("Archaea", "Asgard · Euryarchaeota", 648, 152),
        ("Eukarya", "Plantae · Fungi · Animalia", 782, 152),
    ]
    for dom, sub_txt, x, y in domain_boxes:
        lines.append(f'    <rect class="box" x="{x}" y="{y}" width="132" height="78"/>')
        lines.append(
            f'    <text class="txt" x="{x + 66}" y="{y + 24}" text-anchor="middle">'
            f"{escape(dom)}</text>"
        )
        parts = sub_txt.split(" · ")
        for idx, part in enumerate(parts):
            lines.append(
                f'    <text class="sub" x="{x + 66}" y="{y + 44 + idx * 16}" '
                f'text-anchor="middle">{escape(part)}</text>'
            )

    lines.extend(
        [
            '    <text class="sub" x="712" y="452" text-anchor="middle">'
            "Links: geometor/thompson · phyllotaxis · phi-WORKS/propagate</text>",
            "  </g>",
            "</svg>",
        ]
    )
    return "\n".join(lines) + "\n"
