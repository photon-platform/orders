:order: 4
:nav_title: Classification of Nature
:breadcrumb_title: Classification of Nature
:kicker: Regnum · Classis · Ordo · Genus · Species ↔ Phylogeny
:excerpt: Compares Carl Linnaeus's 1735 five-rank Systema Naturae (Mineral, Vegetable 24 classes, Animal 6 classes) directly against Carl Woese's molecular Three-Domain phylogeny.
:description: Compares Carl Linnaeus's 1735 five-rank Systema Naturae (Mineral, Vegetable 24 classes, Animal 6 classes) directly against Carl Woese's molecular Three-Domain phylogeny.
:featured_image: /_static/images/nature_taxonomy.svg
:card_image: /_static/images/nature_taxonomy.svg

Classification of Nature — Linnaeus (1735) vs. Woese Three Domains
==================================================================

.. rubric:: Regnum · Classis · Ordo · Genus · Species ↔ Phylogeny

:mod:`photon_platform.orders.models.nature` models Carl Linnaeus's 1735 ranked five-level hierarchy (``Regnum → Classis → Ordo → Genus → Species`` across *Lapideum*, *Vegetabile* [24 classes], and *Animale* [6 classes] — see :doc:`/linnaeus_1735/index`) alongside Carl Woese's modern Three-Domain molecular phylogeny (*Bacteria*, *Archaea*, *Eukarya*), and exports structured botanical lineages to ``phi-WORKS/propagate``.

.. figure:: /_static/images/nature_taxonomy.svg
   :alt: Classification of Nature — Linnaeus 1735 Three Kingdoms vs. Woese Three Domains
   :align: center

   Generated via :func:`photon_platform.orders.models.render_nature_taxonomy_svg`.
