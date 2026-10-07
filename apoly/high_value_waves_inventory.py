"""Pin the downloaded waves 44/45 without managing or rewriting their mirror.

The three acquisition ledgers define membership, not source availability or
versions. Existing September selections remain authoritative unless a ledger
names a newer explicit local version. Byte-identical overlaps reuse frozen
source references and are not read again.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
import json
import os
from pathlib import Path
import re
import subprocess

from september_inventory import (
    ROOT, MIRROR, archive_sources, decode_text, load_effective_inventory,
    pin_file, regular_source, sha_bytes, text_properties, _page_ranges, _pdf_text,
)

SCHEMA = "October2026HighValueWaveInventory-v1"
ID_RE = re.compile(r"^(\d{4}\.\d{5})(?:v([1-9]\d*))?$")
MANIFESTS = (
    ("wave44", "wave44-manifest.jsonl"),
    ("wave45-user-list", "wave45-manifest.jsonl"),
    ("wave45-october-extension", "wave-45-manifest.jsonl"),
)


def _commentless(text: str) -> str:
    return re.sub(r"(?<!\\)%[^\n]*", "", text)


def _passive_title(text: str) -> str | None:
    """Read a literal title declaration; do not expand TeX or infer a theorem."""
    text = _commentless(text)
    match = re.search(r"\\title(?:\s*\[[^\]]*\])?\s*\{", text)
    if not match:
        return None
    start = match.end()
    depth, end = 1, start
    while end < len(text) and depth:
        if text[end] in "{}" and (end == 0 or text[end - 1] != "\\"):
            depth += 1 if text[end] == "{" else -1
        end += 1
    return " ".join(text[start:end - 1].split()) if depth == 0 else None


def _files(directory: Path) -> list[Path]:
    files = []
    for parent, directories, names in os.walk(directory, followlinks=False):
        directories[:] = sorted(d for d in directories if not (Path(parent) / d).is_symlink())
        files.extend(Path(parent) / name for name in sorted(names)
                     if not (Path(parent) / name).is_symlink() and (Path(parent) / name).is_file())
    return files


def _availability(directory: Path, repository_root: Path) -> dict:
    files = _files(directory)
    archive = directory / "source.tar"
    metadata = [pin_file(directory / name, repository_root) for name in ("metadata.md", "metadata.json")
                if (directory / name).is_file()]
    return {
        "source_dir": os.path.relpath(directory, repository_root),
        "directory_exists": directory.is_dir(),
        "source_archive": pin_file(archive, repository_root) if archive.is_file() else None,
        "source_archive_format": "pdf" if archive.is_file() and _is_pdf(archive) else "not_passively_identified_as_pdf",
        "metadata": metadata,
        "extracted_tex_count": sum(path.suffix.lower() in {".tex", ".ltx"} for path in files),
        "top_level_pdf_count": sum(path.parent == directory and path.suffix.lower() == ".pdf" for path in files),
    }


def _is_pdf(path: Path) -> bool:
    with path.open("rb") as stream:
        return stream.read(5) == b"%PDF-"


def _inspect(directory: Path, repository_root: Path, availability: dict) -> dict:
    identity = ID_RE.fullmatch(directory.name)
    if identity is None:
        raise ValueError("unsupported source directory identity: " + directory.name)
    base, version = identity[1], int(identity[2]) if identity[2] else None
    md_path, json_path = directory / "metadata.md", directory / "metadata.json"
    md = md_path.read_text(encoding="utf-8", errors="replace") if md_path.exists() else ""
    structured, errors = {}, []
    if json_path.exists():
        try:
            structured = json.loads(json_path.read_text())
        except (OSError, ValueError):
            errors.append("metadata_json_unreadable")
    claims = {"dirname": version}
    claimed_id = structured.get("id")
    if isinstance(claimed_id, str) and ID_RE.fullmatch(claimed_id):
        match = ID_RE.fullmatch(claimed_id)
        if match[1] != base:
            errors.append("metadata_base_id_conflict")
        elif match[2]:
            claims["metadata_id"] = int(match[2])
    if isinstance(structured.get("version"), int) and structured["version"] > 0:
        claims["metadata_version"] = structured["version"]
    md_versions = sorted({int(value) for value in re.findall(re.escape(base) + r"v([1-9]\d*)", md)})
    if len(md_versions) == 1:
        claims["metadata_md"] = md_versions[0]
    elif md_versions:
        errors.append("metadata_md_multiple_versions")
    values = {value for value in claims.values() if value is not None}
    if len(values) > 1:
        errors.append("version_claim_conflict")
    if version is None and len(values) == 1:
        version = next(iter(values))
    if version is None:
        errors.append("version_unresolved")

    sources, support = [], []
    assets = {"metadata": availability["metadata"], "source_archives": [], "pdfs": [], "html": []}
    if availability["source_archive"]:
        assets["source_archives"].append(availability["source_archive"])
    source_texts = []
    files = _files(directory)
    native_pdf = [path for path in files
                  if (path.name == "source.tar" or path.suffix.lower() in {".tex", ".ltx", ".pdf"})
                  and _is_pdf(path)]
    for path in files:
        relative = path.relative_to(directory).as_posix()
        if path.suffix.lower() in {".tex", ".ltx"}:
            if path in native_pdf:
                errors.append("pdf_bytes_stored_under_tex_name:" + relative)
                continue
            ref = regular_source(path, relative, repository_root)
            if ref:
                sources.append(ref)
                text = decode_text(path.read_bytes())
                source_texts.append((ref, text))
                if ref.get("embedded_nul_characters"):
                    errors.append("embedded_nul_in_text:" + relative)
            else:
                errors.append("nontext_or_oversized_tex:" + relative)
        elif path.suffix.lower() in {".sty", ".cls", ".bst", ".bbl", ".bib", ".dtx"}:
            support.append({"path": os.path.relpath(path, repository_root), "bytes": path.stat().st_size,
                            "role": "package_or_bibliography"})
    if not any(ref["role"] == "primary_tex" for ref in sources):
        for archive in assets["source_archives"]:
            if _is_pdf(repository_root / archive["path"]):
                errors.append("pdf_eprint_stored_under_archive_name")
                continue
            recovered, archive_errors = archive_sources(repository_root / archive["path"], repository_root)
            sources.extend(recovered)
            errors.extend(archive_errors)
    if not any(ref["role"] == "primary_tex" for ref in sources):
        converted_digests = set()
        pdf_candidates = ([directory / "source.tar"] if directory / "source.tar" in native_pdf else [])
        pdf_candidates += [path for path in files if path.parent == directory and path.suffix.lower() == ".pdf"]
        pdf_candidates += [path for path in native_pdf if path not in pdf_candidates]
        for path in pdf_candidates:
            if re.fullmatch(r"(?:plot|fig|figure|diagram|image)[-_ ]?\d+", path.stem, re.I):
                continue
            pin = pin_file(path, repository_root)
            if pin["sha256"] in converted_digests:
                continue
            converted_digests.add(pin["sha256"])
            assets["pdfs"].append(pin)
            try:
                text, conversion = _pdf_text(path)
                if text.strip():
                    sources.append({**pin, **text_properties(text.encode("utf-8")), "role": "primary_pdf",
                                    "reader_encoding": "pdf-text", "conversion": conversion,
                                    "page_line_ranges": _page_ranges(text)})
            except (ValueError, OSError, subprocess.SubprocessError) as error:
                errors.append("pdf_text_unavailable:" + path.name + ":" + type(error).__name__)

    title = structured.get("title")
    title_origin = "local_metadata" if title else "unresolved"
    if not title:
        ordered_texts = sorted(source_texts, key=lambda item: (not item[0]["root_document"], item[0]["path"]))
        for ref, text in ordered_texts:
            title = _passive_title(text)
            if title:
                title_origin = "passive_tex_title_declaration"
                break
    categories = structured.get("categories") or sorted(set(re.findall(
        r"\b(?:math|cs|stat|physics|q-bio|q-fin|econ)\.[A-Za-z-]+\b", md)))

    include_records = []
    include_re = re.compile(r"\\(?:input|include|subfile)\s*(?:\{([^}]+)\}|([^\s%{}]+))")
    for ref, text in source_texts:
        for match in include_re.finditer(_commentless(text)):
            literal = (match[1] or match[2]).strip()
            if "\\" in literal or "#" in literal:
                include_records.append({"source_path": ref["path"], "target": literal,
                                        "status": "dynamic_target_not_resolved"})
                continue
            current = repository_root / ref["path"]
            candidates = [current.parent / literal, directory / "source" / literal]
            if not Path(literal).suffix:
                candidates += [Path(str(path) + ".tex") for path in candidates]
            resolved = next((path for path in candidates if path.is_file() and not path.is_symlink()), None)
            include_records.append({"source_path": ref["path"], "target": literal,
                "status": "local_file_present" if resolved else "literal_target_not_found",
                **({"resolved_path": os.path.relpath(resolved, repository_root)} if resolved else {})})
    status = ("tex_readable" if any(ref["role"] == "primary_tex" for ref in sources)
              else "pdf_text_readable" if any(ref["role"] == "primary_pdf" for ref in sources)
              else "archive_only_unreadable" if assets["source_archives"]
              else "metadata_only_not_acquired")
    return {"paper_id": f"{base}v{version}" if version is not None else base, "base_id": base,
            "version": version, "version_resolution": {"claims": claims,
                "method": "explicit_local_identity" if version is not None else "unresolved"},
            "title": title, "metadata_origin": title_origin, "categories": categories,
            "primary_category": structured.get("primary_category"),
            "source_dir": availability["source_dir"], "source_files": sources, "assets": assets,
            "asset_status": status, "exceptional_states": sorted(set(errors)),
            "nonprimary_files": support, "ignored_symlinks": [],
            "tex_includes": include_records, "source_completeness": "passive_inventory_only",
            "aliases": [], "historical_versions": [],
            "acquired": bool(sources or assets["source_archives"] or assets["pdfs"])}


def build_wave_inventory(mirror: Path = MIRROR, repository_root: Path = ROOT,
                         prior_path: Path | None = None) -> tuple[list[dict], list[dict]]:
    prior_path = prior_path or repository_root / "literature/september-2026/inventory.jsonl"
    prior_pin = pin_file(prior_path, repository_root)
    corrections_path = prior_path.with_name("inventory-corrections.jsonl")
    correction_pin = pin_file(corrections_path, repository_root) if corrections_path.exists() else None
    prior_rows = load_effective_inventory(prior_path, corrections_path)
    prior = {row["base_id"]: (line, row) for line, row in enumerate(prior_rows, 1)}
    rows, memberships, seen = [], [], set()
    for wave, filename in MANIFESTS:
        manifest_path = mirror / "corpus-runs" / filename
        manifest_pin = pin_file(manifest_path, repository_root)
        for line, text in enumerate(manifest_path.read_text().splitlines(), 1):
            entry = json.loads(text)
            base = entry["arxiv_id"]
            if base in seen:
                raise ValueError("duplicate wave membership requires explicit reconciliation: " + base)
            seen.add(base)
            directory = mirror / "sources/arxiv" / entry.get("dir", base)
            availability = _availability(directory, repository_root)
            membership = {"schema": "October2026HighValueWaveMembership-v1", "base_id": base,
                "wave": wave, "manifest": manifest_pin, "manifest_line": line,
                "manifest_row": entry, "current_availability": availability}
            if base not in prior:
                selected = _inspect(directory, repository_root, availability)
                action = "new_source"
            else:
                prior_line, frozen = prior[base]
                old_digests = {pin["sha256"] for kind in ("source_archives", "pdfs", "html")
                               for pin in frozen["assets"][kind]}
                current_digest = (availability["source_archive"] or {}).get("sha256")
                dir_identity = ID_RE.fullmatch(directory.name)
                current_version = int(dir_identity[2]) if dir_identity and dir_identity[2] else None
                if current_digest in old_digests:
                    selected = deepcopy(frozen)
                    action = "reuse_prior_intake"
                elif current_version is not None and (frozen["version"] is None or current_version > frozen["version"]):
                    selected = _inspect(directory, repository_root, availability)
                    action = "new_explicit_version"
                    selected["historical_versions"] = [{"paper_id": frozen["paper_id"],
                        "source_dir": frozen["source_dir"], "version": frozen["version"],
                        "asset_status": frozen["asset_status"], "ordering": "prior_unresolved_asset"}]
                else:
                    selected = deepcopy(frozen)
                    action = "preserve_prior_with_unresolved_variant"
                    selected["additional_variants"] = [{
                        "source_dir": availability["source_dir"], "version": None,
                        "version_resolution": {"method": "unresolved_download_identity"},
                        "ordering": "unresolved_not_asserted_older_or_newer",
                        "asset_status": "extracted_tex_present_not_read",
                        "assets": {"metadata": availability["metadata"],
                            "source_archives": [availability["source_archive"]] if availability["source_archive"] else []},
                        "extracted_tex_count": availability["extracted_tex_count"]}]
                selected["prior_intake"] = {"inventory": prior_pin, "inventory_line": prior_line,
                    "paper_id": frozen["paper_id"], "reading_policy": "reuse_without_source_read_replay",
                    **({"inventory_corrections": correction_pin} if correction_pin else {})}
                selected["source_overlap"] = {**selected["prior_intake"],
                    "current_download_byte_identical": current_digest in old_digests}
                if current_digest in old_digests and current_version != frozen["version"]:
                    selected["source_overlap"]["download_asset_alias"] = availability
                    selected["source_overlap"]["version_guard"] = (
                        "byte_identical_download_directory_suffix_does_not_upgrade_frozen_identity")
            if availability["source_archive_format"] == "pdf":
                selected["source_exceptions"] = [{"type": "SourceException",
                    "code": "pdf_eprint_mislabeled_as_source_tar_and_main_tex",
                    "archive": availability["source_archive"],
                    "disposition": "reuse_prior_exact_pdf_bytes" if action == "reuse_prior_intake" else "pdf_text_conversion_pinned",
                    "guard": "filename_and_download_directory_do_not_establish_tex_or_a_new_arxiv_version"}]
            selected.update({"schema": SCHEMA, "source_type": "arxiv", "source_collection": "waves44-45",
                "collection": "poly-assist-waves44-45",
                "intake_action": action, "wave_memberships": [{"wave": wave, "manifest_line": line}],
                "selection_policy": "preserve_frozen_september_selection_except_new_explicit_local_version; unresolved_downloads_not_ordered",
                "authority": "source_inventory", "automatic_promotions": 0})
            membership.update({"selected_paper_id": selected["paper_id"], "intake_action": action,
                               "actual_asset_status": selected["asset_status"]})
            rows.append(selected)
            memberships.append(membership)
    return sorted(rows, key=lambda row: row["base_id"]), memberships


def write_wave_inventory(output: Path, rows: list[dict], memberships: list[dict]) -> None:
    targets = [output / "inventory-waves.jsonl", output / "wave-memberships.jsonl"]
    if any(path.exists() for path in targets):
        raise FileExistsError("frozen wave inventory already exists")
    output.mkdir(parents=True, exist_ok=True)
    for path, records in zip(targets, (rows, memberships)):
        path.write_text("".join(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n" for row in records))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mirror", type=Path, default=MIRROR)
    parser.add_argument("--output", type=Path, default=ROOT / "literature/october-2026-high-value")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows, memberships = build_wave_inventory(args.mirror)
    if args.write:
        write_wave_inventory(args.output, rows, memberships)
    print(json.dumps({"inventory_count": len(rows), "membership_count": len(memberships),
        "intake_action_counts": dict(Counter(row["intake_action"] for row in rows)),
        "asset_status_counts": dict(Counter(row["asset_status"] for row in rows)),
        "unresolved_title_count": sum(not row["title"] for row in rows),
        "inventory_sha256": sha_bytes(b"".join((json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n").encode() for row in rows))}, indent=2))


if __name__ == "__main__":
    main()
