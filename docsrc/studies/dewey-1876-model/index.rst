:order: 3
:nav_title: Dewey 1876 Model
:breadcrumb_title: Dewey 1876 Model
:kicker: Amherst 1876 · 927 Assigned Slots · 73 Reserved Slots
:excerpt: Machine-readable transcription of all 1,000 three-digit slots (000–999) from Melvil Dewey's 1876 Amherst first edition, supporting exact historical diffing against modern DDC and LCC.
:description: Machine-readable transcription of all 1,000 three-digit slots (000–999) from Melvil Dewey's 1876 Amherst first edition, supporting exact historical diffing against modern DDC and LCC.
:featured_image: /_static/images/plates/study_dewey-1876-model.svg
:card_image: /_static/images/plates/study_dewey-1876-model.svg

Dewey (1876) — Vision-Verified 1,000-Class Data Model
=====================================================

.. rubric:: Amherst 1876 · 927 Assigned Slots · 73 Reserved Slots

:mod:`photon_platform.orders.models.dewey_1876` loads all **1,000 three-digit slots** (``000``–``999``: 927 assigned 1876 headings and 73 blank reserved slots) directly from ``resources/dewey_1876/classes_1876.json``, transcribed via multimodal vision from folios ``0021``–``0030`` of the UC Berkeley proof witness (:doc:`/dewey_1876/index`).

.. figure:: /_static/images/plates/study_dewey-1876-model.svg
   :alt: Dewey 1876 Ten-Class Decimal Wheel
   :align: center

   Ten main classes (``000``–``900``) subdivided recursively into 100 divisions and 1,000 three-digit sections.

Query any slot or compare historical shifts from Amherst 1876 to modern DDC and LCC:

.. code-block:: bash

   photon-orders dewey --code 513
   photon-orders dewey --code 720 --json
