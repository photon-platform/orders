:navigation: header
:order: 15
:nav_title: Studies

=====================================================
Library Systems, Mount Angel LCC & PMEST Concordance
=====================================================

.. rubric:: Executable Models Linking Physical Library Architecture to Classification Orders

Mount Angel Abbey Library — LCC Spatial Stack Map
-------------------------------------------------

Alvar Aalto's **Mount Angel Abbey Library** (1970, digitally reconstructed in `phiarchitect/mountangel <https://phiarchitect.github.io/mount_angel/>`_) organizes its collections under the **Library of Congress Classification (LCC)** system. :data:`photon_platform.orders.MOUNT_ANGEL_SHELF_MAP` maps LCC subject bays directly onto Aalto's four stepped architectural levels:

.. list-table::
   :header-rows: 1
   :widths: 20 12 16 24 28

   * - Architectural Level
     - Elevation
     - LCC Schedules
     - Stack Furniture
     - Collection & Daylight Character
   * - **Main Entry & Control**
     - ``0'-0"``
     - ``A``, ``Z``
     - Circulation desk, exhibition cases & periodical reading fan
     - General reference, rare-book exhibitions, bibliography under the north curved clerestory scoop.
   * - **Mezzanine Reference Gallery**
     - ``-5'-4"``
     - ``B``, ``BX``, ``NA``
     - Aalto 3-shelf birch reference bookwalls ringing the reading well
     - Monastic theology, philosophy, liturgy, and architectural reference bathed in indirect skylight.
   * - **Level 2 — Upper General Stacks**
     - ``-14'-0"``
     - ``B–F``, ``M``, ``N``, ``P``
     - Aalto 6-shelf full-height radial birch stacks & study carrels
     - History, theology, sacred music, fine arts & architecture, literature facing the Willamette Valley bluff.
   * - **Level 1 — Lower Stacks & Vaults**
     - ``-28'-6"``
     - ``G–L``, ``Q/QA``, ``T/TH``, ``Z``
     - Full-height stacks, folio tables & controlled archival vaults
     - Sciences, Euclidean geometry (``QA``), building construction (``TH``), and rare folios.

.. figure:: ../_static/images/information_orders_morphologies.svg
   :alt: Three Structural Morphologies of Information and Library Orders
   :align: center

   Generated via ``photon-orders render-svg`` comparing LCC/Dewey trees, Ranganathan PMEST facets, and Engelbart/Nelson hypergraphs.

Six-Order Cross-Classification Concordance
------------------------------------------

:data:`photon_platform.orders.KNOWLEDGE_CONCORDANCE` aligns core **phi ARCHITECT** domains across six classic orders (and exports natively to W3C SKOS JSON-LD via ``photon-orders concordance --skos``):

.. list-table::
   :header-rows: 1
   :widths: 22 14 14 14 20 16

   * - Domain
     - LCC
     - Dewey (1876)
     - UDC
     - Ranganathan PMEST
     - Diderot (1751)
   * - **Classical Architectural Orders**
     - ``NA2810–2817``
     - ``729.32``
     - ``72.012.3:729.32``
     - ``NA,4;stone:proportion.Italy'J62``
     - Imagination → Architecture Civile
   * - **Building Specs & IFC**
     - ``TH425–2031``
     - ``690–692``
     - ``69.001.3(083.7)``
     - ``D3,1;concrete:specification.US'N63``
     - Mémoire → Arts & Métiers
   * - **Library Classification**
     - ``Z696–697``
     - ``025.4``
     - ``025.44/.45``
     - ``2,51;knowledge:classification.World'N33``
     - Raison → Logique → Ordre
   * - **Euclidean Geometry**
     - ``QA440–485``
     - ``513``
     - ``514.112``
     - ``B6,2;conic:construction.Alexandria'C``
     - Raison → Géométrie
   * - **Benedictine Abbey Libraries**
     - ``BX3001 / Z679``
     - ``271.1 / 727.8``
     - ``27-789.22:027.7``
     - ``Q62,67;liturgy:architecture.Oregon'N70``
     - Mémoire → Histoire Ecclésiastique
   * - **Hypertext & Hypergraphs**
     - ``QA76.76 / Z699``
     - ``005.75``
     - ``004.65:002``
     - ``2:55;hypergraph:transclusion.US'N62``
     - Raison → Art de Communiquer (*Renvois*)

Dewey 1876 — Vision-Verified 1,000-Class Data Model
---------------------------------------------------

:mod:`photon_platform.orders.models.dewey_1876` loads all 1,000 three-digit slots (``000``–``999``: 927 assigned 1876 headings and 73 blank reserved slots) directly from ``resources/dewey_1876/classes_1876.json``, transcribed via multimodal vision from folios ``0021``–``0030`` of the UC Berkeley proof witness (:doc:`/dewey_1876/index`). Use ``photon-orders dewey --code 513`` or ``compare_1876_to_modern("019")`` to trace historical shifts from Amherst 1876 to modern DDC and LCC.

Classification of Nature — Linnaeus (1735) vs. Woese Three Domains
------------------------------------------------------------------

:mod:`photon_platform.orders.models.nature` models Carl Linnaeus's 1735 ranked five-level hierarchy (``Regnum → Classis → Ordo → Genus → Species`` across *Lapideum*, *Vegetabile* [24 classes], and *Animale* [6 classes] — see :doc:`/linnaeus_1735/index`) alongside Carl Woese's modern Three-Domain molecular phylogeny (*Bacteria*, *Archaea*, *Eukarya*), and exports structured botanical lineages to ``phi-WORKS/propagate``.

.. figure:: ../_static/images/nature_taxonomy.svg
   :alt: Classification of Nature — Linnaeus 1735 Three Kingdoms vs. Woese Three Domains
   :align: center

   Generated via :func:`photon_platform.orders.models.render_nature_taxonomy_svg`.

Periodic Table — Mendeleev (1869/1871), IUPAC & Charles Janet Left-Step
-----------------------------------------------------------------------

:mod:`photon_platform.orders.models.periodic` models all **118 chemical elements** from first-principles Madelung ``(n + l, n)`` orbital filling, verifying Mendeleev's quantitative 1869/1871 *eka-* predictions (:doc:`/mendeleev_1869/index`), projecting Béguyer de Chancourtois's 1862 3D cylindrical *Vis Tellurique* helix, and rendering both the modern 18-column **IUPAC** table and **Charles Janet's 1928 Left-Step Quantum Table** (exact doubled ``2k^2`` period lengths ``2, 2, 8, 8, 18, 18, 32, 32``).

.. figure:: ../_static/images/periodic_janet.svg
   :alt: Charles Janet (1928) Left-Step Quantum Periodic Table
   :align: center

   **Charles Janet (1928) Left-Step Periodic Table** rendered by :func:`photon_platform.orders.models.render_janet_periodic_svg`, revealing exact ``f → d → p → s`` block ordering and ``2k^2`` period symmetry.

.. figure:: ../_static/images/periodic_iupac.svg
   :alt: Modern 18-Column IUPAC Periodic Table of 118 Elements
   :align: center

   **IUPAC 18-Column Periodic Table** rendered by :func:`photon_platform.orders.models.render_iupac_periodic_svg`.

