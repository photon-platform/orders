:order: 5
:nav_title: Periodic Table Models
:breadcrumb_title: Periodic Table Models
:kicker: 118 Elements · Madelung (n + l, n) · 2k² Period Symmetry
:excerpt: Derives all 118 elements from Madelung (n + l, n) orbital filling, verifying Mendeleev's eka-element predictions and rendering both the 18-column IUPAC and Charles Janet's Left-Step tables.
:description: Derives all 118 elements from Madelung (n + l, n) orbital filling, verifying Mendeleev's eka-element predictions and rendering both the 18-column IUPAC and Charles Janet's Left-Step tables.
:featured_image: /_static/images/periodic_janet.svg
:card_image: /_static/images/periodic_janet.svg

Periodic Table — Mendeleev (1869/1871), IUPAC & Charles Janet Left-Step
=======================================================================

.. rubric:: 118 Elements · Madelung (n + l, n) · 2k² Period Symmetry

:mod:`photon_platform.orders.models.periodic` models all **118 chemical elements** from first-principles Madelung ``(n + l, n)`` orbital filling, verifying Mendeleev's quantitative 1869/1871 *eka-* predictions (:doc:`/mendeleev_1869/index`), projecting Béguyer de Chancourtois's 1862 3D cylindrical *Vis Tellurique* helix, and rendering both the modern 18-column **IUPAC** table and **Charles Janet's 1928 Left-Step Quantum Table** (exact doubled ``2k²`` period lengths ``2, 2, 8, 8, 18, 18, 32, 32``).

.. figure:: /_static/images/periodic_janet.svg
   :alt: Charles Janet (1928) Left-Step Quantum Periodic Table
   :align: center

   **Charles Janet (1928) Left-Step Periodic Table** rendered by :func:`photon_platform.orders.models.render_janet_periodic_svg`, revealing exact ``f → d → p → s`` block ordering and ``2k²`` period symmetry.

.. figure:: /_static/images/periodic_iupac.svg
   :alt: Modern 18-Column IUPAC Periodic Table of 118 Elements
   :align: center

   **IUPAC 18-Column Periodic Table** rendered by :func:`photon_platform.orders.models.render_iupac_periodic_svg`.
