:navigation: header
:order: 25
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
