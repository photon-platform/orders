"""Demonstrate photon-platform/orders LCC (Mount Angel), PMEST, SKOS, and SVG generation."""

from __future__ import annotations

import json
from pathlib import Path

from photon_platform.orders import (
    MOUNT_ANGEL_SHELF_MAP,
    PMESTFacetFormula,
    load_shelf,
    parse_lcc_call_number,
    render_information_orders_svg,
)


def main() -> None:
    """Run the information & library orders demonstration and write its SVG diagram."""
    shelf = load_shelf()
    print("=== Information Orders Shelf Summary ===")
    print(json.dumps(shelf.summary(), indent=2))

    print("\n=== Mount Angel Abbey Library — LCC Spatial Stack Map ===")
    for zone in MOUNT_ANGEL_SHELF_MAP:
        print(f"  {zone.level_name} ({zone.elevation_ft}): {', '.join(zone.lcc_classes)}")

    samples = ["NA2810 .V5 1562", "NA2515 .P3 1570", "QA451 .H4 1926", "BX3004 .B4"]
    parsed = sorted((parse_lcc_call_number(c) for c in samples), key=lambda x: x.shelf_sort_key)
    print("\n=== Canonical LCC Shelf Sort Order ===")
    for call in parsed:
        print(f"  {call.canonical}")

    pmest = PMESTFacetFormula(
        basic_class="NA",
        personality="4_orders",
        matter="limestone",
        energy="proportion",
        space="Italy",
        time="J62",
    )
    print(f"\n=== Ranganathan PMEST Synthesis ===\n  {pmest.colon_notation}")

    repo_root = Path(__file__).resolve().parents[1]
    svg_path = repo_root / "docsrc" / "_static" / "images" / "information_orders_morphologies.svg"
    svg_path.parent.mkdir(parents=True, exist_ok=True)
    svg_path.write_text(render_information_orders_svg(), encoding="utf-8")
    print(f"\nGenerated SVG diagram: {svg_path}")


if __name__ == "__main__":
    main()
