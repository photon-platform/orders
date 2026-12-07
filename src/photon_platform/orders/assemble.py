"""Multi-edition deterministic Digital Scriptorium assembler for ``photon-platform/orders``.

Compiles compact primary classification codices directly from ``resources/<edition>/`` into
``docsrc/<edition>/``:

- ``dewey_1876`` — Melvil Dewey, *A Classification and Subject Index* (Amherst, 1876)
- ``linnaeus_1735`` — Carl Linnaeus, *Systema Naturae* (Leiden, 1735)
- ``mendeleev_1869`` — Dmitri Mendeleev, *Periodic Law & Tables* (1869–1871)
- ``lcc`` — Library of Congress Classification Outlines (Classes B, N, Q, Z)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        audit_edition_structure,
        emit_repo_stats_rst,
        load_structure_map,
        parse_folio_rst,
        render_provenance_table,
        sync_unit_graphics,
    )
except ModuleNotFoundError:  # Fallback to sibling checkout in monorepo
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_collection_containers,
        audit_edition_structure,
        emit_repo_stats_rst,
        load_structure_map,
        parse_folio_rst,
        render_provenance_table,
        sync_unit_graphics,
    )

GH_ORG = "photon-platform"
GH_REPO = "orders"
GH_BRANCH = "main"

EDITIONS: dict[str, dict[str, str]] = {
    "dewey_1876": {
        "book_docsrc": "dewey_1876",
        "mode": "english_native",
    },
    "linnaeus_1735": {
        "book_docsrc": "linnaeus_1735",
        "mode": "bilingual",
    },
    "mendeleev_1869": {
        "book_docsrc": "mendeleev_1869",
        "mode": "bilingual",
    },
    "lcc": {
        "book_docsrc": "lcc",
        "mode": "english_native",
    },
}

_LANG_LABELS: dict[str, tuple[str, str]] = {
    "la": ("Latin", "la"),
    "de": ("German", "de"),
    "ru": ("Russian", "ru"),
    "it": ("Italian", "it"),
    "fr": ("French", "fr"),
}

__all__ = [
    "EDITIONS",
    "assemble_edition",
    "main",
]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _discover_units(smap: dict[str, Any]) -> list[tuple[str, list[str], dict[str, Any]]]:
    ordered: list[str] = []
    by_unit: dict[str, list[str]] = {}
    meta_by_unit: dict[str, dict[str, Any]] = {}
    for fid, info in sorted((smap.get("folios") or {}).items()):
        if not isinstance(info, dict):
            continue
        unit = str(info.get("unit") or "").strip().strip("/")
        if not unit:
            continue
        if unit not in by_unit:
            ordered.append(unit)
            by_unit[unit] = []
            meta_by_unit[unit] = info
        by_unit[unit].append(fid)
    return [(u, by_unit[u], meta_by_unit[u]) for u in ordered]


def _render_heading(title: str) -> str:
    return f"{title}\n{'=' * len(title)}"


def _render_figures(records: list[FolioRecord]) -> str:
    blocks: list[str] = []
    for rec in records:
        for gfx in rec.graphics:
            if not gfx.publish_png:
                continue
            caption = gfx.caption or rec.title
            blocks.append(
                f".. figure:: {gfx.file}\n"
                f"   :class: archival-plate\n"
                f"   :alt: {caption}\n\n"
                f"   {caption}"
            )
    return "\n\n".join(blocks)


def _render_track_doc(
    *,
    title: str,
    tracks: str,
    folios_header: str,
    order: int,
    nav_title: str,
    excerpt: str,
    body: str,
    figure_block: str = "",
    extra_meta: dict[str, str] | None = None,
) -> str:
    lines = [
        ":layout: book",
        f":order: {order}",
        f":nav_title: {nav_title}",
        f":tracks: {tracks}",
        f":folios: {folios_header}",
    ]
    if excerpt:
        lines.append(f":excerpt: {excerpt}")
    if extra_meta:
        for k, v in extra_meta.items():
            if v:
                lines.append(f":{k}: {v}")
    lines.extend(["", _render_heading(title), ""])
    if figure_block:
        lines.extend([figure_block, ""])
    if body.strip():
        lines.extend([body.strip(), ""])
    return "\n".join(lines).rstrip() + "\n"


def assemble_edition(
    edition_slug: str,
    *,
    repo_root: str | Path | None = None,
    write: bool = True,
    notes_only: bool = False,
) -> dict[str, Any]:
    """Deterministically compile one consolidated edition under ``photon-platform/orders``.

    Args:
        edition_slug: Key in :data:`EDITIONS` (``"dewey_1876"``, ``"linnaeus_1735"``,
            or ``"mendeleev_1869"``).
        repo_root: Repository root directory (defaults to parent of ``src/``).
        write: When False, run in dry-run check mode.
        notes_only: When True, rewrite only ``notes.rst`` files.

    Returns:
        Structured assembly and audit report dictionary.
    """
    if edition_slug not in EDITIONS:
        raise ValueError(f"Unknown edition {edition_slug!r}; expected one of {sorted(EDITIONS)}")
    root = (
        Path(repo_root).expanduser().resolve()
        if repo_root is not None
        else Path(__file__).resolve().parents[3]
    )
    ed_cfg = EDITIONS[edition_slug]
    ed_dir = root / "resources" / edition_slug
    folio_dir = ed_dir / "folios"
    smap = load_structure_map(ed_dir)
    book_rel = str(smap.get("book_docsrc") or ed_cfg["book_docsrc"])
    book_docsrc = root / "docsrc" / book_rel

    audit = audit_edition_structure(ed_dir)
    collections_res = assemble_collection_containers(
        ed_dir, book_docsrc, write=write and not notes_only
    )

    changed_files: list[str] = []
    units_report: list[dict[str, Any]] = []

    # 1. Container summaries
    if not notes_only:
        summaries_dir = ed_dir / "summaries"
        for coll in smap.get("collections") or []:
            rel = str(coll.get("path") or "").strip().strip("/")
            src_name = "book.rst" if not rel else f"{rel}.rst"
            dst_rel = Path("summary.rst") if not rel else Path(rel) / "summary.rst"
            src_sum = summaries_dir / src_name
            if not src_sum.is_file():
                continue
            c_title = f"{coll.get('title', src_name.removesuffix('.rst'))} — Summary"
            c_tracks = str(coll.get("tracks") or "English: index | Summary: summary")
            rendered = (
                f":layout: book\n:tracks: {c_tracks}\n\n"
                f"{_render_heading(c_title)}\n\n"
                f"{src_sum.read_text(encoding='utf-8').strip()}\n"
            )
            dst_path = book_docsrc / dst_rel
            if _write_if_changed(dst_path, rendered, write=write):
                changed_files.append(dst_path.relative_to(root).as_posix())

    # 2. Leaf units
    is_english_native = ed_cfg["mode"] == "english_native"
    for unit_rel, fids, umeta in _discover_units(smap):
        records = [
            parse_folio_rst(folio_dir / f"{fid}.rst", structure_entry=smap["folios"][fid])
            for fid in fids
            if (folio_dir / f"{fid}.rst").is_file()
        ]
        if not records:
            continue

        unit_dir = book_docsrc / unit_rel
        orig_lang = str(umeta.get("language") or "en").strip().lower()
        folios_hdr = ", ".join(f"{edition_slug}:{fid}" for fid in fids)
        order_num = int(umeta.get("order") or 1)
        en_title = str(umeta.get("title") or records[0].title)
        orig_title = str(umeta.get("orig_title") or en_title)
        nav_title = str(umeta.get("page") or records[0].page or fids[0])
        fig_block = _render_figures(records)
        card_img = next((g.file for r in records for g in r.graphics if g.publish_png), "")

        sum_src = ed_dir / "summaries" / f"{unit_rel}.rst"
        notes_src = ed_dir / "notes" / f"{unit_rel}.rst"
        sum_body = sum_src.read_text(encoding="utf-8").strip() if sum_src.is_file() else ""
        notes_body = notes_src.read_text(encoding="utf-8").strip() if notes_src.is_file() else ""
        excerpt = sum_body.splitlines()[0][:220] if sum_body else en_title

        folio_body = "\n\n".join("\n\n".join(r.body_blocks) for r in records)

        if is_english_native or orig_lang == "en":
            tracks_str = "English: index | Summary: summary | Notes: notes"
            en_body = folio_body
            orig_stem = ""
        else:
            lang_label, orig_stem = _LANG_LABELS.get(orig_lang, (orig_lang.upper(), orig_lang))
            tracks_str = (
                f"English: index | {lang_label}: {orig_stem} | Summary: summary | Notes: notes"
            )
            en_src = ed_dir / "en" / f"{unit_rel}.rst"
            en_body = en_src.read_text(encoding="utf-8").strip() if en_src.is_file() else folio_body

        if not notes_only:
            if write:
                sync_unit_graphics(records, unit_dir, invert_art_pngs=True)

            idx_doc = _render_track_doc(
                title=en_title,
                tracks=tracks_str,
                folios_header=folios_hdr,
                order=order_num,
                nav_title=nav_title,
                excerpt=excerpt,
                body=en_body,
                figure_block=fig_block,
                extra_meta={
                    "canonical_id": nav_title,
                    "card_image": card_img,
                    "media_style": "dark-plate" if card_img else "",
                },
            )
            if _write_if_changed(unit_dir / "index.rst", idx_doc, write=write):
                changed_files.append((unit_dir / "index.rst").relative_to(root).as_posix())

            if orig_stem:
                orig_doc = _render_track_doc(
                    title=orig_title,
                    tracks=tracks_str,
                    folios_header=folios_hdr,
                    order=order_num,
                    nav_title=nav_title,
                    excerpt="",
                    body=folio_body,
                    figure_block=fig_block,
                    extra_meta={"canonical_id": nav_title},
                )
                if _write_if_changed(unit_dir / f"{orig_stem}.rst", orig_doc, write=write):
                    changed_files.append(
                        (unit_dir / f"{orig_stem}.rst").relative_to(root).as_posix()
                    )

            sum_doc = _render_track_doc(
                title=f"{en_title} — Summary",
                tracks=tracks_str,
                folios_header=folios_hdr,
                order=order_num,
                nav_title=nav_title,
                excerpt="",
                body=sum_body,
            )
            if _write_if_changed(unit_dir / "summary.rst", sum_doc, write=write):
                changed_files.append((unit_dir / "summary.rst").relative_to(root).as_posix())

        prov = render_provenance_table(
            records,
            repo_root=root,
            gh_org=GH_ORG,
            gh_repo=GH_REPO,
            gh_branch=GH_BRANCH,
            unit_rel_docsrc=f"{book_rel}/{unit_rel}",
        )
        notes_full = f"{notes_body}\n\n{prov}".strip() if notes_body else prov
        notes_doc = _render_track_doc(
            title=f"{en_title} — Critical Notes",
            tracks=tracks_str,
            folios_header=folios_hdr,
            order=order_num,
            nav_title=nav_title,
            excerpt="",
            body=notes_full,
        )
        if _write_if_changed(unit_dir / "notes.rst", notes_doc, write=write):
            changed_files.append((unit_dir / "notes.rst").relative_to(root).as_posix())

        units_report.append(
            {
                "unit": unit_rel,
                "folios": fids,
                "language": orig_lang,
                "graphics": sum(len(r.graphics) for r in records),
            }
        )

    stats_res = emit_repo_stats_rst(root, write=write and not notes_only)
    return {
        "ok": bool(audit.get("ok")),
        "edition": edition_slug,
        "audit": audit,
        "collections_count": len(collections_res),
        "collections": collections_res,
        "units_count": len(units_report),
        "units": units_report,
        "changed_count": len(changed_files),
        "changed_files": changed_files,
        "stats_written": bool(stats_res),
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for multi-edition ``photon-platform/orders`` assembly."""
    parser = argparse.ArgumentParser(description="Assemble photon-platform/orders Book Codices.")
    parser.add_argument("--repo", default=".", help="Repository root path")
    parser.add_argument("--edition", default=None, help="Single edition slug (default: all)")
    parser.add_argument("--check", action="store_true", help="Dry-run check mode")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)
    targets = [args.edition] if args.edition else sorted(EDITIONS)
    results = [
        assemble_edition(ed, repo_root=args.repo, write=not args.check) for ed in targets
    ]
    ok = all(r["ok"] for r in results)
    if args.json:
        print(json.dumps({"ok": ok, "editions": results}, indent=2))
    else:
        for r in results:
            print(f"{r['edition']}: {r['units_count']} units (ok={r['ok']})")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
