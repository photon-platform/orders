:navigation: header
:order: 15
:nav_title: Process

================================================
Gathering, Diagram Capture & Parametric Process
================================================

.. rubric:: Shared Cross-Org Orders Protocol v1.0 — From Historic Knowledge Trees & Library Schedules to Executable Taxonomies

``photon-platform/orders`` uses the exact same **6-stage Orders Protocol v1.0** shared with ``phiarchitect/orders`` and ``geometor/orders``.

The Six Lifecycle Stages
------------------------

.. list-table::
   :header-rows: 1
   :widths: 16 20 24 40

   * - Stage
     - Status Tag
     - Primary Tooling
     - Deliverable & Verification Gate
   * - **0. Discovery & Shelf Entry**
     - ``stage_1_cataloged``
     - ``resources/shelf.json`` + ``catalog.py``
     - Record work metadata, pillar, ``order_kind``, ``rights_status``, verified archival URLs (LOC, Internet Archive, ETH e-rara, Gallica BnF, W3C), targeted diagrams/trees, and parametric engine target.
   * - **1. Archival Mirroring**
     - ``stage_2_mirrored``
     - ``harvester.py`` / ``clerk gather url``
     - Mirror public-domain & open-standard primary sources (LCC schedules, Dewey 1876, Cutter, Gessner, Naudé, Wilkins, Diderot 1751, Linnaeus, SKOS) into git-ignored ``resources/mirror/<slug>/`` with SHA-256 ledger in ``resources/provenance.json``.
   * - **2. Folio Ingestion**
     - ``stage_2_mirrored``
     - ``publish folio-ingest`` + ``publish folio-links --optimize-scans``
     - Render 300-DPI lossless ``<NNNN>.png`` scans and classify every title page, fold-out chart, schedule, and index in ``structure_map.json``.
   * - **3. Vision Transcription & Visual Diagram Capture**
     - ``stage_3_folios_vetted``
     - Multimodal vision + ``publish folio``
     - **Never rely on PDF OCR.** Transcribe primary witnesses via vision. Capture iconic trees and charts (*Arbor Porphyriana*, Llullian wheels, Ramist braces, *Système figuré* fold-out, Otlet Mundaneum diagrams) as calibrated interactive ``.euclid-graphic`` SVGs.
   * - **4. Codex Compilation**
     - ``stage_4_codex_live``
     - ``publish assemble`` + ``publish build``
     - Compile multi-track ``:layout: book`` codices (original language + direct-voice English + ``summary.rst`` + ``notes.rst``).
   * - **5. Parametric Modeling & SKOS Export**
     - ``stage_5_parametric_modeled``
     - ``src/photon_platform/orders/parametric.py``
     - Compile schedules and facet grammars into executable Python parsers, shelf sorters, PMEST synthesizers, cross-system concordances, and W3C SKOS JSON-LD vocabularies.
