:navigation: header
:order: 20
:nav_title: Sources
:title: Archival Sources & Multi-Book Metrics

=====================================
Archival Sources & Multi-Book Metrics
=====================================

.. include:: _stats.rst.inc

Captured Primary Witnesses
--------------------------

1. **Melvil Dewey (1876) —** :doc:`/dewey_1876/index`
   - *A Classification and Subject Index for Cataloguing and Arranging the Books and Pamphlets of a Library* (Amherst, Mass., 1876).
   - **Witness:** Internet Archive ``classificationan00dewerich`` (University of California Berkeley proof copy signed by J. C. Rowell, 90 digitized scans, 42 printed pages + bound 1876 *Call for a Library Conference*).
   - **Paired Model:** ``resources/dewey_1876/classes_1876.json`` (all 1,000 three-digit slots: 927 assigned + 73 blank reserved) and :mod:`photon_platform.orders.models.dewey_1876`.

2. **Carl Linnaeus (1735) —** :doc:`/linnaeus_1735/index`
   - *Systema Naturae, sive Regna Tria Naturae Systematice Proposita per Classes, Ordines, Genera, & Species* (Leiden: Theodor Haak, 1735 — *editio princeps*).
   - **Witness:** Missouri Botanical Garden / Internet Archive ``mobot31753002972252`` (13 digitized imperial-folio scans, 12 printed broadsheets).
   - **Paired Model:** :mod:`photon_platform.orders.models.nature` (Linnaeus 1735 three kingdoms vs. Woese Three Domains + ``phi-WORKS/propagate`` export).

3. **Dmitri Mendeleev (1869–1871) —** :doc:`/mendeleev_1869/index`
   - *Опытъ системы элементовъ* (St. Petersburg broadside, 17 Feb / 1 Mar 1869) and *Die periodische Gesetzmässigkeit der chemischen Elemente — Tabelle II* (*Annalen der Chemie*, 1871).
   - **Witnesses:** Public-domain archival plates (3 high-contrast scans inverted as dark plates).
   - **Paired Model:** :mod:`photon_platform.orders.models.periodic` (all 118 elements, exact Madelung ``(n + l, n)`` subshell filling, Charles Janet 1928 Left-Step ``2k^2`` symmetry, IUPAC table, and 3D *Vis Tellurique* helix).

4. **Library of Congress Classification Outlines (B, N, Q, Z) —** :doc:`/lcc/index`
   - *Library of Congress Classification Outlines: Class B (Philosophy, Psychology, Religion), Class N (Fine Arts / Architecture), Class Q (Science / Mathematics / Chemistry / Natural History), and Class Z (Bibliography & Library Science)*.
   - **Witnesses:** Official US Public-Domain Library of Congress PDFs (``lcco_b.pdf``, ``lcco_n.pdf``, ``lcco_q.pdf``, ``lcco_z.pdf`` — 50 crisp folios, 9 dark-plate schedule banners).
   - **Paired Model:** ``resources/lcc/schedules_na_qa_bx_z.json`` and :mod:`photon_platform.orders.models.lcc_schedules` (range lookup, call-number resolution, and spatial mapping to Alvar Aalto's Mount Angel Abbey Library).
