:order: 2
:nav_title: Six-Order Concordance
:breadcrumb_title: Six-Order Concordance
:kicker: LCC · Dewey 1876 · UDC · Ranganathan PMEST · Diderot
:excerpt: Aligns core domains across six classic knowledge orders (enumerative trees, faceted PMEST lattices, and orthogonal hypergraphs) with native W3C SKOS JSON-LD export.
:description: Aligns core domains across six classic knowledge orders (enumerative trees, faceted PMEST lattices, and orthogonal hypergraphs) with native W3C SKOS JSON-LD export.
:featured_image: /_static/images/information_orders_morphologies.svg
:card_image: /_static/images/information_orders_morphologies.svg

Six-Order Cross-Classification Concordance & W3C SKOS
=====================================================

.. rubric:: LCC · Dewey 1876 · UDC · Ranganathan PMEST · Diderot

:data:`photon_platform.orders.KNOWLEDGE_CONCORDANCE` aligns core **phi ARCHITECT** domains across six classic orders (and exports natively to W3C SKOS JSON-LD via ``photon-orders concordance --skos``):

.. figure:: /_static/images/information_orders_morphologies.svg
   :alt: Three Structural Morphologies of Information and Library Orders
   :align: center

   Generated via ``photon-orders render-svg`` comparing LCC/Dewey trees, Ranganathan PMEST facets, and Engelbart/Nelson hypergraphs.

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
