"""Executable taxonomy, natural-history, and quantum-periodic models for Information Orders."""

from __future__ import annotations

from .dewey_1876 import (
    Dewey1876Entry,
    compare_1876_to_modern,
    load_dewey_1876,
    lookup_dewey_1876,
    search_dewey_1876,
)
from .nature import (
    LINNAEUS_1735_KINGDOMS,
    TAXONOMIC_RANKS,
    WOESE_DOMAINS,
    KingdomSpec,
    TaxonNode,
    export_propagate_taxonomy,
    render_nature_taxonomy_svg,
)
from .periodic import (
    ELEMENTS_118,
    MENDELEEV_PREDICTIONS,
    ElementSpec,
    JanetCell,
    MendeleevPrediction,
    electron_configuration,
    janet_coordinates,
    janet_period_lengths,
    madelung_subshells,
    render_iupac_periodic_svg,
    render_janet_periodic_svg,
    telluric_helix_point,
)

__all__ = [
    "ELEMENTS_118",
    "LINNAEUS_1735_KINGDOMS",
    "MENDELEEV_PREDICTIONS",
    "TAXONOMIC_RANKS",
    "WOESE_DOMAINS",
    "Dewey1876Entry",
    "ElementSpec",
    "JanetCell",
    "KingdomSpec",
    "MendeleevPrediction",
    "TaxonNode",
    "compare_1876_to_modern",
    "electron_configuration",
    "export_propagate_taxonomy",
    "janet_coordinates",
    "janet_period_lengths",
    "load_dewey_1876",
    "lookup_dewey_1876",
    "madelung_subshells",
    "render_iupac_periodic_svg",
    "render_janet_periodic_svg",
    "render_nature_taxonomy_svg",
    "search_dewey_1876",
    "telluric_helix_point",
]
