# PHOTON • `orders` (`photon-platform/orders`)

Classic information orders, library classification systems (**Library of Congress Classification / LCC** as used at Mount Angel Abbey Library, **Dewey 1876**, **Otlet / UDC**, **Ranganathan Colon / PMEST**, **Cutter**, **Bliss**, **Gessner**, **Naudé**), visual knowledge trees, systems hierarchies, and executable parametric taxonomy engines — sibling to [`photon-platform/engelbart`](file:///home/phi/PROJECTS/photon-platform/engelbart/GEMINI.md), [`photon-platform/nelson`](file:///home/phi/PROJECTS/photon-platform/nelson/GEMINI.md), [`phiarchitect/orders`](file:///home/phi/PROJECTS/phiarchitect/orders/GEMINI.md), and [`geometor/orders`](file:///home/phi/PROJECTS/geometor/orders/GEMINI.md).

---

## 1. Repository Identity & Shared Orders Protocol

- **Organization**: `photon-platform` (`PHOTON`)
- **Package**: `photon_platform.orders` (`src/photon_platform/orders/`, Python 3.13 stdlib-only)
- **CLI**: `photon-orders` (`summary`, `shelf`, `lcc`, `pmest`, `concordance`, `harvest-plan`, `render-svg`, `--json`)
- **Cross-Org Peers**: Follows the shared **Orders Protocol v1.0** (`resources/shelf.json` → rights-aware `harvester.py` → `publish folio` diagram capture → executable taxonomy models) alongside `phiarchitect/orders` and `geometor/orders`.

---

## 2. Key Modules & Paths

- `resources/shelf.json` — Master shelf of 24 classic library, taxonomy, systems, and formal-prescription works across 4 pillars (`library-systems`, `knowledge-trees`, `systems-hierarchies`, `formal-prescriptions`), tracking 25 visual plates/trees.
- `src/photon_platform/orders/catalog.py` — Typed `ShelfCatalog`, `OrderWork`, and `DrawingPlateSpec` JSON loader and validator.
- `src/photon_platform/orders/harvester.py` — Polite SHA-256 archival downloader writing raw public-domain / open-standard files into git-ignored `resources/mirror/` and tracked `resources/provenance.json`.
- `src/photon_platform/orders/parametric.py` — Executable **Library of Congress Classification (LCC)** 21-class model, call-number parser & shelf-order sort key, **Mount Angel Abbey Library** architectural-to-LCC stack map (`MOUNT_ANGEL_SHELF_MAP`), **Dewey 1876** ten-class table, **Ranganathan PMEST** facet synthesizer, six-order concordance, W3C **SKOS JSON-LD** exporter, and SVG morphology diagram generator.
- `docsrc/` — Sphinx Foundation portal documenting the 24-work canon (`docsrc/canon/`), LCC / Mount Angel / PMEST / concordance studies (`docsrc/studies/`), usage, and demos.

### Six-Stage Orders Protocol v1.0 (Internal Workflow)

| Stage | Status Tag | Tooling | Gate |
| :--- | :--- | :--- | :--- |
| 0. Discovery & Shelf Entry | `stage_1_cataloged` | `resources/shelf.json` + `catalog.py` | Record metadata, pillar, `order_kind`, `rights_status`, archival URLs, plates, and parametric target. |
| 1. Archival Mirroring | `stage_2_mirrored` | `harvester.py` / `clerk gather url` | Mirror PD & open-standard sources into git-ignored `resources/mirror/<slug>/` with SHA-256 ledger in `resources/provenance.json`. |
| 2. Folio Ingestion | `stage_2_mirrored` | `publish folio-ingest` + `publish folio-links --optimize-scans` | Render 300-DPI `<NNNN>.png` scans and classify folios/charts in `structure_map.json`. |
| 3. Vision Transcription & Diagrams | `stage_3_folios_vetted` | Multimodal vision + `publish folio` | Never rely on PDF OCR; capture trees and charts as calibrated `.euclid-graphic` SVGs. |
| 4. Codex Compilation | `stage_4_codex_live` | `publish assemble` + `publish build` | Compile multi-track `:layout: book` codices where warranted. |
| 5. Parametric Modeling & SKOS | `stage_5_parametric_modeled` | `src/photon_platform/orders/parametric.py` | Compile schedules and facet grammars into Python parsers, concordances, and W3C SKOS JSON-LD. |

---

## 3. Guardrails

1. **Rights Hygiene & Mirror Isolation**: Never commit PDFs or `resources/mirror/` downloads to git. Automated harvesting applies strictly to `public_domain` and `open_standard` works (LCC, Dewey 1876, Cutter, Gessner, Naudé, Porphyry, Llull, Ramus, Bacon, Wilkins, Diderot 1751, Linnaeus, W3C SKOS).
2. **Strict Content / Code Separation**: Keep executable taxonomy engines and SKOS generators in `src/` and `docsrc/studies/`, never inside historical Book Codex folios.
3. **Strict Write Boundary**: Do not modify `photon-platform/publish`, `photon-platform/clerk`, `photon-platform/engelbart`, or `photon-platform/nelson` unless explicitly requested.

---

## 4. Verification Commands (Offline Sandbox Safe)

```bash
pytest /home/phi/PROJECTS/photon-platform/orders/tests -c /home/phi/PROJECTS/photon-platform/orders/pyproject.toml
ruff check --no-cache /home/phi/PROJECTS/photon-platform/orders/src /home/phi/PROJECTS/photon-platform/orders/tests /home/phi/PROJECTS/photon-platform/orders/demos
publish build --repo /home/phi/PROJECTS/photon-platform/orders --jobs 4 --json
```
