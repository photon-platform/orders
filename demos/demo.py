"""Demonstrate photon-platform/orders LCC (Mount Angel), PMEST, SKOS, and SVG generation."""

from __future__ import annotations

import json
from pathlib import Path

from photon_platform.orders import (
    MOUNT_ANGEL_SHELF_MAP,
    PMESTFacetFormula,
    load_shelf,
    mount_angel_bay_for_call_number,
    parse_lcc_call_number,
    render_information_orders_svg,
    render_mount_angel_lcc_svg,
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
    img_dir = repo_root / "docsrc" / "_static" / "images"
    img_dir.mkdir(parents=True, exist_ok=True)
    svg_path = img_dir / "information_orders_morphologies.svg"
    svg_path.write_text(render_information_orders_svg(), encoding="utf-8")
    ma_svg = img_dir / "mount_angel_lcc_section.svg"
    ma_svg.write_text(render_mount_angel_lcc_svg(), encoding="utf-8")
    print(f"\nGenerated SVG diagrams: {svg_path}, {ma_svg}")
    print("\n=== Mount Angel Call-Number Resolution ===")
    for call_str in ("NA2810 .V5 1562", "BX3001 .B4", "QA451 .H4 1926", "Z696 .U4"):
        bay = mount_angel_bay_for_call_number(call_str)
        lvl = bay["mount_angel_level"]
        print(f"  {bay['call_number']} -> {lvl} ({bay['elevation_ft']}) [{bay['folio_ref']}]")


if __name__ == "__main__":
    main()
