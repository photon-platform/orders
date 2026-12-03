"""Rights-aware archival harvester and SHA-256 provenance ledger for Information Orders."""

from __future__ import annotations

import hashlib
import json
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

from .catalog import DEFAULT_SHELF_PATH, OrderWork, load_shelf

__all__ = [
    "MirrorRecord",
    "harvest_work",
    "load_provenance",
    "mirror_path_for_url",
    "plan_harvest",
]

_REPO_ROOT = Path(__file__).resolve().parents[3]
_DEFAULT_MIRROR_DIR = _REPO_ROOT / "resources" / "mirror"
_DEFAULT_PROVENANCE_PATH = _REPO_ROOT / "resources" / "provenance.json"
_USER_AGENT = "PHOTON-Orders-Archivist/0.1 (+https://github.com/photon-platform/orders)"


@dataclass(frozen=True, slots=True)
class MirrorRecord:
    """Verified download provenance entry persisted in ``resources/provenance.json``."""

    slug: str
    url: str
    mirror_rel: str
    sha256: str
    size_bytes: int
    content_type: str
    fetched_utc: str


def mirror_path_for_url(slug: str, url: str, mirror_dir: Path = _DEFAULT_MIRROR_DIR) -> Path:
    """Compute a deterministic git-ignored local path for an archival resource URL.

    Args:
        slug: Canonical work slug from ``shelf.json``.
        url: Source archival URL.
        mirror_dir: Root mirror directory (git-ignored).

    Returns:
        Target local file path inside ``mirror_dir / slug``.
    """
    parsed = urllib.parse.urlsplit(url)
    leaf = Path(urllib.parse.unquote(parsed.path)).name or "index.html"
    if "." not in leaf:
        leaf = f"{leaf}.html"
    safe_leaf = "".join(ch if ch.isalnum() or ch in "._-" else "_" for ch in leaf)
    return mirror_dir / slug / safe_leaf


def plan_harvest(
    shelf_path: Path = DEFAULT_SHELF_PATH,
    slug: str | None = None,
) -> list[dict[str, object]]:
    """Build an offline dry-run acquisition manifest respecting copyright policy.

    Args:
        shelf_path: Path to ``resources/shelf.json``.
        slug: Optional single work slug filter.

    Returns:
        List of harvest plan entries detailing allowed public-domain/open targets.
    """
    shelf = load_shelf(shelf_path)
    targets: tuple[OrderWork, ...]
    if slug is not None:
        work = shelf.get(slug)
        targets = (work,) if work is not None else ()
    else:
        targets = shelf.works

    plan: list[dict[str, object]] = []
    for work in targets:
        if not work.harvestable:
            continue
        plan.append(
            {
                "slug": work.slug,
                "title": work.title,
                "rights_status": work.rights_status,
                "urls": list(work.archive_urls),
                "target_dir": str(Path("resources") / "mirror" / work.slug),
                "plates_targeted": [plate.plate_id for plate in work.drawing_plates],
            }
        )
    return plan


def load_provenance(path: Path = _DEFAULT_PROVENANCE_PATH) -> list[MirrorRecord]:
    """Read verified mirror records from ``resources/provenance.json``.

    Args:
        path: Path to provenance ledger JSON.

    Returns:
        List of recorded :class:`MirrorRecord` entries.
    """
    if not path.is_file():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    return [MirrorRecord(**item) for item in raw.get("records", ())]


def harvest_work(
    slug: str,
    shelf_path: Path = DEFAULT_SHELF_PATH,
    mirror_dir: Path = _DEFAULT_MIRROR_DIR,
    provenance_path: Path = _DEFAULT_PROVENANCE_PATH,
    timeout_s: int = 30,
) -> list[MirrorRecord]:
    """Download public-domain or open-standard archival sources for a work with SHA-256 tracking.

    Args:
        slug: Canonical work slug in ``shelf.json``.
        shelf_path: Path to ``shelf.json``.
        mirror_dir: Git-ignored mirror storage root.
        provenance_path: Tracked JSON ledger path.
        timeout_s: HTTP request timeout in seconds.

    Returns:
        List of newly recorded :class:`MirrorRecord` items.

    Raises:
        ValueError: If the slug is unknown or not cleared for automated harvesting.
    """
    shelf = load_shelf(shelf_path)
    work = shelf.get(slug)
    if work is None:
        raise ValueError(f"Unknown work slug: {slug!r}")
    if not work.harvestable:
        raise ValueError(
            f"Work {slug!r} has rights_status={work.rights_status!r} or no archive URLs; "
            "automated mirroring is restricted to public_domain and open_standard entries."
        )

    existing = {rec.url: rec for rec in load_provenance(provenance_path)}
    fetched: list[MirrorRecord] = []
    for url in work.archive_urls:
        dest = mirror_path_for_url(slug, url, mirror_dir=mirror_dir)
        dest.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
        with urllib.request.urlopen(req, timeout=timeout_s) as resp:  # noqa: S310
            payload = resp.read()
            ctype = resp.headers.get("Content-Type", "application/octet-stream")
        dest.write_bytes(payload)
        digest = hashlib.sha256(payload).hexdigest()
        rel = str(dest.relative_to(_REPO_ROOT)) if dest.is_relative_to(_REPO_ROOT) else str(dest)
        rec = MirrorRecord(
            slug=slug,
            url=url,
            mirror_rel=rel,
            sha256=digest,
            size_bytes=len(payload),
            content_type=ctype,
            fetched_utc=datetime.now(timezone.utc).isoformat(),
        )
        existing[url] = rec
        fetched.append(rec)

    provenance_path.parent.mkdir(parents=True, exist_ok=True)
    provenance_path.write_text(
        json.dumps(
            {"records": [asdict(rec) for rec in existing.values()]},
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    return fetched
