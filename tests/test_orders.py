"""Unit and multi-book codex tests for ``photon_platform.orders``."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from photon_platform.orders import (
    DEWEY_1876_CLASSES,
    EDITIONS,
    ELEMENTS_118,
    KNOWLEDGE_CONCORDANCE,
    LCC_MAIN_CLASSES,
    LINNAEUS_1735_KINGDOMS,
    MENDELEEV_PREDICTIONS,
    MOUNT_ANGEL_SHELF_MAP,
    WOESE_DOMAINS,
    PMESTFacetFormula,
    assemble_edition,
    compare_1876_to_modern,
    electron_configuration,
    export_propagate_taxonomy,
    export_skos_jsonld,
    janet_coordinates,
    janet_period_lengths,
    load_dewey_1876,
    load_lcc_schedules,
    load_shelf,
    lookup_dewey_1876,
    lookup_lcc_range,
    madelung_subshells,
    mount_angel_bay_for_call_number,
    parse_lcc_call_number,
    plan_harvest,
    render_information_orders_svg,
    render_iupac_periodic_svg,
    render_janet_periodic_svg,
    render_mount_angel_lcc_svg,
    render_nature_taxonomy_svg,
    search_dewey_1876,
    search_lcc_schedules,
    telluric_helix_point,
)
from photon_platform.orders.app import run

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_shelf_loads_and_validates() -> None:
    """Verify resources/shelf.json validates all 6 pillars (including Nature & Periodic)."""
    shelf = load_shelf()
    summary = shelf.summary()
    assert shelf.imprint.org == "photon-platform"
    assert len(shelf.pillars) == 6
    assert "natural-taxonomies" in shelf.pillars
    assert "periodic-chemical-orders" in shelf.pillars
    assert summary["work_count"] >= 30
    assert summary["plate_count"] >= 30
    for slug in (
        "lcc-library-of-congress-classification",
        "dewey-1876-classification",
        "linnaeus-systema-naturae",
        "mendeleev-periodic-law",
    ):
        work = shelf.get(slug)
        assert work is not None
        assert work.harvestable is True


def test_lcc_parser_and_shelf_order() -> None:
    """Verify LCC call-number parsing and numeric class-number shelf sorting."""
    assert len(LCC_MAIN_CLASSES) == 21
    assert len(MOUNT_ANGEL_SHELF_MAP) == 4
    c_vit = parse_lcc_call_number("NA2515 .V8 1521")
    c_vig = parse_lcc_call_number("NA2810 .V5 1562")
    c_euc = parse_lcc_call_number("QA451 .H4 1926")
    c_ben = parse_lcc_call_number("BX3004 .B4")
    ordered = sorted([c_euc, c_vig, c_ben, c_vit], key=lambda c: c.shelf_sort_key)
    assert [c.class_letters for c in ordered] == ["BX", "NA", "NA", "QA"]
    assert ordered[1].canonical == "NA2515 .V8 1521"
    assert ordered[2].canonical == "NA2810 .V5 1562"
    with pytest.raises(ValueError):
        parse_lcc_call_number("not-a-call-number")


def test_dewey_1876_thousand_classes_model() -> None:
    """Verify all 1,000 vision-verified Dewey 1876 classes, lookup, search, and crosswalk."""
    assert len(DEWEY_1876_CLASSES) == 10
    table = load_dewey_1876()
    assert len(table) == 1000
    assert lookup_dewey_1876("513").label == "Geometry."
    assert lookup_dewey_1876("518").label == "Quaternions."
    assert lookup_dewey_1876("019").label == "Library Economy and Reports."
    assert lookup_dewey_1876("000").label == ""
    hits = search_dewey_1876("Architecture")
    assert any(h.code == "720" for h in hits)
    diff = compare_1876_to_modern("513")
    assert diff["lcc_crosswalk"] == "QA440–699"


def test_nature_linnaeus_woese_and_svg() -> None:
    """Verify Linnaeus 1735 kingdoms, Woese Three Domains, Propagate export, and valid SVG."""
    assert len(LINNAEUS_1735_KINGDOMS) == 3
    assert len(WOESE_DOMAINS) == 3
    prop = export_propagate_taxonomy()
    assert prop["schema"] == "photon.orders.nature.v1"
    assert len(prop["taxa"]) >= 3
    assert any(t["binomial"] == "Acanthus mollis" for t in prop["taxa"])
    svg = render_nature_taxonomy_svg()
    assert "<script" not in svg.lower()
    assert ET.fromstring(svg).tag.endswith("svg")


def test_periodic_118_madelung_janet_helix_and_svgs() -> None:
    """Verify 118 elements, exact Madelung filling, Janet 2k^2 periods, helix, and SVGs."""
    assert len(ELEMENTS_118) == 118
    assert len(MENDELEEV_PREDICTIONS) >= 3
    assert janet_period_lengths() == (2, 2, 8, 8, 18, 18, 32, 32)
    assert sum(janet_period_lengths()) == 120
    assert len(madelung_subshells()) >= 19
    assert electron_configuration(1) == [("1s", 1)]
    assert electron_configuration(2) == [("1s", 2)]
    assert electron_configuration(6) == [("1s", 2), ("2s", 2), ("2p", 2)]
    cells = [janet_coordinates(z) for z in range(1, 119)]
    assert len(cells) == 118
    assert cells[1].block == "s" and cells[1].period == 1  # He in Janet s-block
    x, y, z_h = telluric_helix_point(21)
    assert z_h > 3.0 and (x * x + y * y) > 1.0

    for svg in (render_janet_periodic_svg(), render_iupac_periodic_svg()):
        assert "<script" not in svg.lower()
        assert ET.fromstring(svg).tag.endswith("svg")


def test_dewey_pmest_skos_and_cli() -> None:
    """Verify PMEST, SKOS JSON-LD, morphology SVG, and all CLI subcommands."""
    assert len(KNOWLEDGE_CONCORDANCE) >= 5
    formula = PMESTFacetFormula(
        basic_class="NA",
        personality="4",
        matter="stone",
        energy="proportion",
        space="Italy",
        time="J62",
    )
    assert formula.colon_notation == "NA,4;stone:proportion.Italy'J62"
    skos = export_skos_jsonld()
    assert skos["@type"] == "skos:ConceptScheme"
    assert len(skos["skos:hasTopConcept"]) == len(KNOWLEDGE_CONCORDANCE)
    svg = render_information_orders_svg()
    assert ET.fromstring(svg).tag.endswith("svg")
    assert len(plan_harvest()) >= 10

    assert run(["summary", "--json"]) == 0
    assert run(["lcc", "--mount-angel", "--json"]) == 0
    assert run(["lcc", "--parse", "NA2810 .V5 1562"]) == 0
    assert run(["concordance", "--skos"]) == 0
    assert run(["dewey", "--code", "513", "--json"]) == 0
    assert run(["nature", "--propagate"]) == 0
    assert run(["periodic", "--z", "6", "--json"]) == 0


def test_lcc_schedules_and_mount_angel_bay_model() -> None:
    """Verify 50-folio LCC schedules JSON, call-number range lookup, Mount Angel bays, and SVG."""
    entries = load_lcc_schedules()
    assert len(entries) >= 60
    vit_ranges = lookup_lcc_range("NA2515 .V5 1567")
    assert vit_ranges[0].range_label == "NA2500-2599"
    assert vit_ranges[-1].range_label == "NA1-9428"

    ben_bay = mount_angel_bay_for_call_number("BX3001 .B4")
    assert ben_bay["mount_angel_level"] == "Mezzanine Reference Gallery"
    assert ben_bay["primary_schedule"]["range_label"] == "BX2890-4192"
    assert ben_bay["folio_ref"] == "lcc:0021"

    euc_bay = mount_angel_bay_for_call_number("QA451 .H4 1926")
    assert "Level 1" in euc_bay["mount_angel_level"]
    assert euc_bay["primary_schedule"]["range_label"] == "QA440-699"

    lib_bay = mount_angel_bay_for_call_number("Z696 .U4")
    assert "Main Entry" in lib_bay["mount_angel_level"]
    assert lib_bay["primary_schedule"]["range_label"] == "Z696-697"

    hits = search_lcc_schedules("Monasticism")
    assert any(h.range_label == "BX2400-4563" for h in hits)

    svg = render_mount_angel_lcc_svg()
    assert "<script" not in svg.lower()
    assert ET.fromstring(svg).tag.endswith("svg")


def test_multi_book_assembler_idempotent() -> None:
    """Verify all four consolidated editions pass structural audit with zero drift."""
    assert set(EDITIONS.keys()) == {"dewey_1876", "lcc", "linnaeus_1735", "mendeleev_1869"}
    for ed in sorted(EDITIONS):
        res = assemble_edition(ed, repo_root=REPO_ROOT, write=False)
        assert res["ok"] is True, f"{ed} audit failed: {res['audit']}"
        assert res["changed_count"] == 0, f"{ed} drift detected: {res['changed_files']}"
