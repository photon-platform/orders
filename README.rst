===============
PHOTON • orders
===============

**Visit the Online Archive:** `https://photon-platform.github.io/orders <https://photon-platform.github.io/orders>`_

.. image:: docsrc/_static/images/information_orders_morphologies.svg
   :alt: Three Structural Morphologies of Information and Library Orders
   :align: center

Classic information orders, library classification systems (**Library of Congress Classification**, **Dewey 1876**, **Otlet / UDC**, **Ranganathan Colon / PMEST**, **Cutter**, **Bliss**, **Gessner**, **Naudé**), visual knowledge trees, systems hierarchies, and executable taxonomy engines — bridging physical library architecture (`phiarchitect/mountangel <https://github.com/phiarchitect/mountangel>`_ and `phiarchitect/orders <https://github.com/phiarchitect/orders>`_) with hypertext systems (`photon-platform/engelbart <https://github.com/photon-platform/engelbart>`_ and `photon-platform/nelson <https://github.com/photon-platform/nelson>`_).

Core Capabilities
-----------------

- **Curated Seed Shelf** (``resources/shelf.json``): 24 foundational works across four pillars (*Library Systems*, *Universal Knowledge Trees*, *Systems & Hypertext Orders*, and *Formal Prescriptions*), tracking 25 targeted diagrams, fold-out charts, and schedules.
- **Library of Congress Classification (LCC) & Mount Angel Bridge** (``photon_platform.orders.parametric``): Complete 21-class A–Z schedule, exact LCC call-number parser and shelf-filing sort key, and an architectural stack map linking Alvar Aalto's **Mount Angel Abbey Library** levels to LCC collections.
- **Dewey (1876), Ranganathan PMEST & W3C SKOS**: Executable original 1876 Dewey ten-class taxonomy, Ranganathan ``PMEST`` colon-notation synthesizer, six-order concordance, and W3C SKOS JSON-LD export.
- **Rights-Aware Archival Harvester** (``photon_platform.orders.harvester``): Reproducible SHA-256 verified mirroring into git-ignored ``resources/mirror/`` feeding ``publish folio-ingest``.

Quick Start
-----------

.. code-block:: bash

   PYTHONPATH=src python3 -m photon_platform.orders summary
   PYTHONPATH=src python3 -m photon_platform.orders lcc --mount-angel
   PYTHONPATH=src python3 -m photon_platform.orders lcc --parse "NA2810 .V5 1562" --json
   PYTHONPATH=src python3 -m photon_platform.orders pmest NA -p 4 -m stone -e proportion -s Italy -t J62
   PYTHONPATH=src python3 demos/demo.py
