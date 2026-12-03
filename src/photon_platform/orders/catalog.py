"""Typed shelf catalog models and JSON loader for information and library orders."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

__all__ = [
    "DEFAULT_SHELF_PATH",
    "DrawingPlateSpec",
    "ImprintMeta",
    "OrderWork",
    "PillarSpec",
    "ShelfCatalog",
    "load_shelf",
]

_REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_SHELF_PATH = _REPO_ROOT / "resources" / "shelf.json"


@dataclass(frozen=True, slots=True)
class ImprintMeta:
    """Identity metadata for an organization's Orders shelf."""

    org: str
    repo: str
    title: str
    subtitle: str
    domain: str
    protocol_version: str = "1.0"


@dataclass(frozen=True, slots=True)
class PillarSpec:
    """Thematic pillar grouping related library and information order systems."""

    key: str
    title: str
    subtitle: str
    accent: str


@dataclass(frozen=True, slots=True)
class DrawingPlateSpec:
    """Primary diagram, visual tree, fold-out plate, or synoptic table targeted for capture."""

    plate_id: str
    title: str
    capture_mode: str
    notes: str = ""


@dataclass(frozen=True, slots=True)
class OrderWork:
    """Catalog entry for a classic information order, library system, or formal prescription."""

    slug: str
    title: str
    native_title: str
    author: str
    year: str
    pillar: str
    order_kind: str
    rights_status: str
    stage: str
    languages: tuple[str, ...] = ()
    archive_urls: tuple[str, ...] = ()
    drawing_plates: tuple[DrawingPlateSpec, ...] = ()
    parametric_target: str = ""
    cross_org_refs: tuple[str, ...] = ()
    notes: str = ""

    @property
    def harvestable(self) -> bool:
        """Return whether primary scans or open schedules may be mirrored automatically."""
        return (
            self.rights_status in ("public_domain", "open_standard")
            and bool(self.archive_urls)
        )

    def to_dict(self) -> dict[str, Any]:
        """Serialize this work entry to a JSON-compatible dictionary.

        Returns:
            Dictionary representation of the work record.
        """
        data = asdict(self)
        data["languages"] = list(self.languages)
        data["archive_urls"] = list(self.archive_urls)
        data["cross_org_refs"] = list(self.cross_org_refs)
        data["drawing_plates"] = [asdict(plate) for plate in self.drawing_plates]
        return data


@dataclass(frozen=True, slots=True)
class ShelfCatalog:
    """Complete typed catalog loaded from ``resources/shelf.json``."""

    imprint: ImprintMeta
    pillars: dict[str, PillarSpec]
    stages: tuple[str, ...]
    works: tuple[OrderWork, ...] = field(default_factory=tuple)

    def by_pillar(self, pillar_key: str) -> tuple[OrderWork, ...]:
        """Filter works belonging to a specific pillar key.

        Args:
            pillar_key: Canonical pillar slug from :attr:`pillars`.

        Returns:
            Tuple of matching :class:`OrderWork` entries.
        """
        return tuple(work for work in self.works if work.pillar == pillar_key)

    def get(self, slug: str) -> OrderWork | None:
        """Look up a single work by its unique slug.

        Args:
            slug: Kebab-case work identifier.

        Returns:
            Matching :class:`OrderWork`, or ``None`` if absent.
        """
        for work in self.works:
            if work.slug == slug:
                return work
        return None

    def all_plates(self) -> tuple[tuple[OrderWork, DrawingPlateSpec], ...]:
        """Return every registered diagram plate paired with its parent work.

        Returns:
            Tuple of ``(OrderWork, DrawingPlateSpec)`` pairs across the shelf.
        """
        pairs: list[tuple[OrderWork, DrawingPlateSpec]] = []
        for work in self.works:
            for plate in work.drawing_plates:
                pairs.append((work, plate))
        return tuple(pairs)

    def summary(self) -> dict[str, Any]:
        """Compute machine-readable readiness and coverage metrics for the shelf.

        Returns:
            Summary dictionary with work, plate, pillar, rights, and stage counts.
        """
        stage_counts: dict[str, int] = {stage: 0 for stage in self.stages}
        rights_counts: dict[str, int] = {}
        for work in self.works:
            stage_counts[work.stage] = stage_counts.get(work.stage, 0) + 1
            rights_counts[work.rights_status] = rights_counts.get(work.rights_status, 0) + 1
        return {
            "imprint": asdict(self.imprint),
            "work_count": len(self.works),
            "plate_count": len(self.all_plates()),
            "harvestable_count": sum(1 for work in self.works if work.harvestable),
            "pillar_counts": {key: len(self.by_pillar(key)) for key in self.pillars},
            "rights_counts": rights_counts,
            "stage_counts": stage_counts,
        }


def load_shelf(path: Path = DEFAULT_SHELF_PATH) -> ShelfCatalog:
    """Load and validate an Orders shelf manifest from JSON.

    Args:
        path: Filesystem path to ``shelf.json``.

    Returns:
        Validated :class:`ShelfCatalog` instance.

    Raises:
        ValueError: If a work references an unknown pillar or lifecycle stage.
    """
    raw = json.loads(path.read_text(encoding="utf-8"))
    imprint = ImprintMeta(**raw["imprint"])
    pillars = {
        key: PillarSpec(key=key, **spec)
        for key, spec in raw["pillars"].items()
    }
    stages = tuple(raw["stages"])
    works: list[OrderWork] = []
    for item in raw["works"]:
        if item["pillar"] not in pillars:
            raise ValueError(f"Unknown pillar {item['pillar']!r} on work {item['slug']!r}")
        if item["stage"] not in stages:
            raise ValueError(f"Unknown stage {item['stage']!r} on work {item['slug']!r}")
        plates = tuple(DrawingPlateSpec(**plate) for plate in item.get("drawing_plates", ()))
        works.append(
            OrderWork(
                slug=item["slug"],
                title=item["title"],
                native_title=item.get("native_title", item["title"]),
                author=item["author"],
                year=item["year"],
                pillar=item["pillar"],
                order_kind=item["order_kind"],
                rights_status=item["rights_status"],
                stage=item["stage"],
                languages=tuple(item.get("languages", ())),
                archive_urls=tuple(item.get("archive_urls", ())),
                drawing_plates=plates,
                parametric_target=item.get("parametric_target", ""),
                cross_org_refs=tuple(item.get("cross_org_refs", ())),
                notes=item.get("notes", ""),
            )
        )
    return ShelfCatalog(imprint=imprint, pillars=pillars, stages=stages, works=tuple(works))
