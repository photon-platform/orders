# Roadmap — `photon-platform/orders`

## Phase 1 — Foundation & Seed Canon *(Complete)*
- [x] Establish cross-org **Orders Protocol v1.0** (`resources/shelf.json`, typed `catalog.py`, rights-aware `harvester.py`).
- [x] Curate 24 foundational library, knowledge-tree, systems, and formal-prescription works with 25 targeted diagrams.
- [x] Implement **Library of Congress Classification (LCC)** 21-class model, call-number parser, **Mount Angel Abbey Library** stack map, **Dewey (1876)** classes, **Ranganathan PMEST** facet synthesizer, W3C SKOS export, and SVG morphology diagram.
- [x] Compile Sphinx Foundation documentation site via `photon-platform/publish`.

## Phase 2 — Pilot Primary Ingestion (LCC Outline, Dewey 1876 & *Encyclopédie* Tree)
- [ ] Harvest official public-domain Library of Congress Classification free PDF schedules (`NA` Architecture, `QA` Mathematics, `BX` Monasticism, `Z` Library Science) and Melvil Dewey's 42-page 1876 Amherst first edition into git-ignored `resources/mirror/`.
- [ ] Ingest Dewey (1876) and Diderot & d'Alembert's 1751 *Système figuré* fold-out tree via `publish folio-ingest`.
- [ ] Capture the Tree of Porphyry, Llull's *Figura A/T*, Ramist bracket charts, Wilkins's 40-genus tables, and Otlet's *Mundaneum* diagrams as interactive `.euclid-graphic` SVGs.

## Phase 3 — Live Taxonomy & Cross-Repo InterSphinx Synthesis
- [ ] Emit machine-readable LCC + SKOS classification tags consumed by `photon-platform/clerk` and `photon-platform/publish` across all workspace repositories.
- [ ] Link Mount Angel Abbey Library's WebGL 3D stack viewer (`phiarchitect/mountangel`) with live LCC shelf call-number queries.
- [ ] Implement bidirectional structural transforms between LCC/Dewey trees, PMEST/SfB facet lattices, Engelbart Purple Numbers, and Nelson `zzstructure` cells.
