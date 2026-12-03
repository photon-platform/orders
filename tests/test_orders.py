"""Unit tests for photon_platform.orders shelf, LCC/Mount Angel engine, PMEST, and SKOS."""

from __future__ import annotations

import xml.etree.ElementTree as ET

import pytest

from photon_platform.orders import (
    DEWEY_1876_CLASSES,
    KNOWLEDGE_CONCORDANCE,
    LCC_MAIN_CLASSES,
    MOUNT_ANGEL_SHELF_MAP,
    PMESTFacetFormula,
    export_skos_jsonld,
    load_shelf,
    parse_lcc_call_number,
    plan_harvest,
    render_information_orders_svg,
)
from photon_platform.orders.app import run


def test_shelf_loads_and_validates() -> None:
    """Verify resources/shelf.json validates pillars, stages, LCC, and Dewey 1876."""
    shelf = load_shelf()
    summary = shelf.summary()
    assert shelf.imprint.org == "photon-platform"
    assert summary["work_count"] >= 22
    assert summary["plate_count"] >= 22
    lcc = shelf.get("lcc-library-of-congress-classification")
    assert lcc is not None
    assert lcc.harvestable is True
    dewey = shelf.get("dewey-1876-classification")
    assert dewey is not None
    assert dewey.harvestable is True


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


def test_dewey_pmest_and_skos() -> None:
    """Verify Dewey 1876 classes, PMEST colon synthesis, concordance, and SKOS JSON-LD."""
    assert len(DEWEY_1876_CLASSES) == 10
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


def test_svg_and_cli() -> None:
    """Verify SVG output parses as valid XML and CLI subcommands succeed."""
    svg = render_information_orders_svg()
    root = ET.fromstring(svg)
    assert root.tag.endswith("svg")
    assert 'id="order-tree-lcc"' in svg
    assert 'id="order-facet-pmest"' in svg
    assert 'id="order-hypergraph"' in svg
    assert len(plan_harvest()) >= 10
    assert run(["summary", "--json"]) == 0
    assert run(["lcc", "--mount-angel", "--json"]) == 0
    assert run(["lcc", "--parse", "NA2810 .V5 1562"]) == 0
    assert run(["concordance", "--skos"]) == 0
