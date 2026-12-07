"""CLI entrypoint for querying photon-platform/orders library systems and models."""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from .catalog import load_shelf
from .harvester import plan_harvest
from .models import (
    LINNAEUS_1735_KINGDOMS,
    compare_1876_to_modern,
    electron_configuration,
    export_propagate_taxonomy,
    janet_period_lengths,
    search_dewey_1876,
)
from .parametric import (
    KNOWLEDGE_CONCORDANCE,
    LCC_MAIN_CLASSES,
    MOUNT_ANGEL_SHELF_MAP,
    PMESTFacetFormula,
    export_skos_jsonld,
    parse_lcc_call_number,
    render_information_orders_svg,
)

__all__ = ["build_parser", "run"]


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the ``photon-orders`` CLI.

    Returns:
        Configured :class:`argparse.ArgumentParser`.
    """
    parser = argparse.ArgumentParser(
        prog="photon-orders",
        description="Information & Library Orders shelf, LCC/Mount Angel engine, PMEST, and SKOS.",
    )
    sub = parser.add_subparsers(dest="command", required=False)

    p_sum = sub.add_parser("summary", help="Show shelf coverage metrics.")
    p_sum.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_shelf = sub.add_parser("shelf", help="List cataloged information and library order classics.")
    p_shelf.add_argument("--pillar", default=None, help="Filter by pillar key.")
    p_shelf.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_lcc = sub.add_parser("lcc", help="Show LCC main classes or parse a call number.")
    p_lcc.add_argument("--parse", default=None, help="Parse an LCC call number string.")
    p_lcc.add_argument(
        "--mount-angel",
        action="store_true",
        help="Show Mount Angel Abbey Library architectural level to LCC stack map.",
    )
    p_lcc.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_pmest = sub.add_parser("pmest", help="Synthesize a Ranganathan PMEST colon notation string.")
    p_pmest.add_argument("basic_class", help="Basic discipline code (e.g. NA, 2, B6).")
    p_pmest.add_argument("-p", "--personality", default="", help="Personality facet.")
    p_pmest.add_argument("-m", "--matter", default="", help="Matter facet.")
    p_pmest.add_argument("-e", "--energy", default="", help="Energy facet.")
    p_pmest.add_argument("-s", "--space", default="", help="Space facet.")
    p_pmest.add_argument("-t", "--time", default="", help="Time facet.")
    p_pmest.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_conc = sub.add_parser("concordance", help="Show cross-classification concordance.")
    p_conc.add_argument("--skos", action="store_true", help="Emit W3C SKOS JSON-LD export.")
    p_conc.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_plan = sub.add_parser("harvest-plan", help="Show rights-cleared public-domain harvest plan.")
    p_plan.add_argument("--slug", default=None, help="Filter by work slug.")
    p_plan.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_svg = sub.add_parser("render-svg", help="Render the Information Orders morphology SVG.")
    p_svg.add_argument("--out", type=Path, required=True, help="Output SVG file path.")

    p_dewey = sub.add_parser("dewey", help="Query the vision-verified 1,000-class Dewey 1876 data.")
    p_dewey.add_argument("--code", default=None, help="Look up a 3-digit 1876 code (e.g. 513).")
    p_dewey.add_argument("--search", default=None, help="Search 1876 headings by keyword.")
    p_dewey.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_nat = sub.add_parser("nature", help="Inspect Linnaeus 1735 vs. Woese Three-Domain models.")
    p_nat.add_argument("--propagate", action="store_true", help="Emit phi-WORKS/propagate export.")
    p_nat.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    p_per = sub.add_parser("periodic", help="Query 118-element Madelung/Janet quantum table.")
    p_per.add_argument("--z", type=int, default=None, help="Atomic number Z (1..118).")
    p_per.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output.")

    return parser


def run(argv: list[str] | None = None) -> int:
    """Execute the ``photon-orders`` CLI command.

    Args:
        argv: Optional command-line arguments list.

    Returns:
        POSIX exit status code (``0`` on success).
    """
    parser = build_parser()
    args = parser.parse_args(argv)
    command = args.command or "summary"
    shelf = load_shelf()

    if command == "summary":
        payload = shelf.summary()
        if getattr(args, "as_json", False):
            print(json.dumps(payload, indent=2))
        else:
            print(f"{shelf.imprint.title} ({shelf.imprint.org}/{shelf.imprint.repo})")
            print(
                f"Works: {payload['work_count']} | Plates: {payload['plate_count']} | "
                f"Harvestable: {payload['harvestable_count']}"
            )
            for key, count in payload["pillar_counts"].items():
                print(f"  - {key}: {count}")
        return 0

    if command == "shelf":
        works = shelf.by_pillar(args.pillar) if args.pillar else shelf.works
        if args.as_json:
            print(json.dumps([w.to_dict() for w in works], indent=2))
        else:
            for work in works:
                print(f"[{work.stage}] {work.slug} ({work.year}) — {work.title} [{work.author}]")
        return 0

    if command == "lcc":
        if args.parse:
            parsed = parse_lcc_call_number(args.parse)
            data = {
                "canonical": parsed.canonical,
                "class_letters": parsed.class_letters,
                "class_number": str(parsed.class_number),
                "cutter_1": parsed.cutter_1,
                "cutter_2": parsed.cutter_2,
                "year": parsed.year,
            }
            print(json.dumps(data, indent=2) if args.as_json else parsed.canonical)
            return 0
        if args.mount_angel:
            if args.as_json:
                print(json.dumps([asdict(z) for z in MOUNT_ANGEL_SHELF_MAP], indent=2))
            else:
                for zone in MOUNT_ANGEL_SHELF_MAP:
                    classes = ", ".join(zone.lcc_classes)
                    print(f"{zone.level_name} ({zone.elevation_ft}): LCC [{classes}]")
            return 0
        if args.as_json:
            print(json.dumps([asdict(c) for c in LCC_MAIN_CLASSES], indent=2))
        else:
            for spec in LCC_MAIN_CLASSES:
                print(f"{spec.code} — {spec.title}: {spec.scope}")
        return 0

    if command == "pmest":
        formula = PMESTFacetFormula(
            basic_class=args.basic_class,
            personality=args.personality,
            matter=args.matter,
            energy=args.energy,
            space=args.space,
            time=args.time,
        )
        print(json.dumps(formula.to_dict(), indent=2) if args.as_json else formula.colon_notation)
        return 0

    if command == "concordance":
        if args.skos:
            print(json.dumps(export_skos_jsonld(), indent=2))
        elif args.as_json:
            print(json.dumps([row.to_dict() for row in KNOWLEDGE_CONCORDANCE], indent=2))
        else:
            for row in KNOWLEDGE_CONCORDANCE:
                print(f"{row.domain}: LCC={row.lcc} | DDC1876={row.dewey_1876}")
        return 0

    if command == "harvest-plan":
        plan = plan_harvest(slug=args.slug)
        if args.as_json:
            print(json.dumps(plan, indent=2))
        else:
            for item in plan:
                print(f"{item['slug']} ({item['rights_status']}): {len(item['urls'])} archive URLs")
        return 0

    if command == "render-svg":
        svg_text = render_information_orders_svg()
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(svg_text, encoding="utf-8")
        print(f"Wrote {args.out}")
        return 0

    if command == "dewey":
        if args.code:
            diff = compare_1876_to_modern(args.code)
            out = (
                json.dumps(diff, indent=2)
                if args.as_json
                else f"{diff['code']}: {diff['dewey_1876_label']}"
            )
            print(out)
            return 0
        hits = search_dewey_1876(args.search or "Geometry")
        payload = [asdict(h) for h in hits]
        if args.as_json:
            print(json.dumps(payload, indent=2))
        else:
            for h in hits:
                print(f"{h.code} — {h.label} ({h.folio})")
        return 0

    if command == "nature":
        if args.propagate:
            print(json.dumps(export_propagate_taxonomy(), indent=2))
        elif args.as_json:
            print(json.dumps([asdict(k) for k in LINNAEUS_1735_KINGDOMS], indent=2))
        else:
            for k in LINNAEUS_1735_KINGDOMS:
                print(f"{k.latin_name} ({k.english_name}): {k.diagnostic_aphorism}")
        return 0

    if command == "periodic":
        if args.z is not None:
            cfg = electron_configuration(args.z)
            out = (
                json.dumps({"z": args.z, "configuration": cfg})
                if args.as_json
                else f"Z={args.z}: {cfg}"
            )
            print(out)
        else:
            lengths = janet_period_lengths()
            out = (
                json.dumps({"janet_period_lengths": list(lengths)})
                if args.as_json
                else f"Janet 2k^2 periods: {lengths}"
            )
            print(out)
        return 0

    return 1
