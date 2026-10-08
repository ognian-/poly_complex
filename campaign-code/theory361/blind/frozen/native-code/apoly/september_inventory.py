"""Freeze existing September arXiv assets without modifying their mirror.

The filesystem, not acquisition-status rows in SQLite, defines this inventory.
Hashes identify evidence; selecting a latest local version is not a mathematical
promotion, proof audit, or assertion that the whole arXiv month was acquired.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import gzip
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist"
SCHEMA = "September2026ExistingAssetInventory-v1"
ID_RE = re.compile(r"^(2609\.\d{5})(?:v([1-9]\d*))?$")
MAX_TEXT_BYTES = 32 * 1024 * 1024
MAX_ARCHIVE_MEMBERS = 10000
PDF_ENV_PYTHON = Path("/home/ogi-agent/.cache/poly-complex-literature/reader-env/bin/python")


def sha_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def pin_file(path: Path, repository_root: Path = ROOT) -> dict:
    before = path.stat()
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            digest.update(block)
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise RuntimeError(f"source changed while hashing: {path}")
    return {"path": os.path.relpath(path, repository_root),
            "sha256": digest.hexdigest(), "bytes": before.st_size,
            "mtime_ns": before.st_mtime_ns}


def decode_text(data: bytes) -> str:
    """Shared, reproducible source decoding; never silently edit raw evidence."""
    return data.decode("utf-8", errors="replace")


def text_properties(data: bytes) -> dict:
    text = decode_text(data)
    return {"line_count": len(text.splitlines()),
            "text_sha256": sha_bytes(text.encode("utf-8")),
            "text_encoding": "utf-8-with-replacement",
            "replacement_characters": text.count("\ufffd"),
            "embedded_nul_characters": text.count("\0")}


def _textual_tex(data: bytes) -> bool:
    if not data:
        return False
    if b"\0" not in data:
        return True
    # One stray end-of-file NUL does not make an otherwise ASCII manuscript
    # unreadable. Preserve it and its exact hash; never strip or repair evidence.
    return (data.count(b"\0") <= max(3, len(data) // 1000)
            and bool(re.search(rb"\\(?:documentclass|begin\s*\{document\})", data)))


def source_role(relative: str, text: str) -> str:
    parts = [p.lower() for p in Path(relative).parts]
    if any(p in {"anc", "ancillary", "ancillaries"} for p in parts[:-1]):
        return "ancillary_tex"
    if any(p in {"generated", "generated_tables", "generated-data"} for p in parts[:-1]):
        return "author_generated_companion"
    if re.search(r"\\(?:documentclass|begin\s*\{document\})", text):
        return "primary_tex"
    name = Path(relative).stem.lower()
    if (name in {"macros", "commands", "newcommands", "packages", "usepackages",
                 "preamble", "header", "defs", "notation", "figstyle"}
            or name.endswith("style") or "macros" in name):
        return "tex_support"
    if any(p in {"fig", "figs", "figures", "diagrams"} for p in parts[:-1]):
        return "figure_tex"
    if "generated" in name:
        return "author_generated_companion"
    return "primary_tex"


def _pdf_text(path: Path) -> tuple[str, dict]:
    """Convert locally to stdout only, with page boundaries preserved."""
    if shutil.which("pdftotext"):
        command = ["pdftotext", "-layout", "-enc", "UTF-8", str(path), "-"]
        result = subprocess.run(command, check=True, capture_output=True, timeout=120)
        version = subprocess.run(["pdftotext", "-v"], capture_output=True,
                                 text=True, timeout=10).stderr.splitlines()[0]
        return decode_text(result.stdout), {"backend": "pdftotext", "version": version,
                 "command": ["pdftotext", "-layout", "-enc", "UTF-8", "{path}", "-"]}
    if PDF_ENV_PYTHON.exists():
        program = ("import json,pypdf,sys; "
                   "reader=pypdf.PdfReader(sys.argv[1]); "
                   "print(json.dumps({'text':'\\f'.join(p.extract_text() or '' for p in reader.pages),"
                   "'version':pypdf.__version__}))")
        result = subprocess.run([str(PDF_ENV_PYTHON), "-c", program, str(path)],
                                check=True, capture_output=True, text=True, timeout=120)
        decoded = json.loads(result.stdout)
        return decoded["text"], {"backend": "pypdf", "version": decoded["version"],
                    "interpreter": str(PDF_ENV_PYTHON),
                    "command": "pypdf.PdfReader(path); form-feed-join(page.extract_text() or '')"}
    try:
        import pypdf
    except ImportError as error:
        raise ValueError("PDF converter unavailable: install pdftotext or pypdf outside mirror") from error
    reader = pypdf.PdfReader(str(path))
    text = "\f".join(page.extract_text() or "" for page in reader.pages)
    return text, {"backend": "pypdf", "version": importlib.metadata.version("pypdf"),
                  "command": "pypdf.PdfReader(path); form-feed-join(page.extract_text() or '')"}


def _page_ranges(text: str) -> list[dict]:
    ranges, offset = [], 0
    contents = text.split("\f")
    for page, content in enumerate(contents, 1):
        if page > 1 and not content.strip() and page == len(contents):
            break
        start = len(text[:offset].splitlines()) + 1
        end = max(start, len(text[:offset + len(content)].splitlines()))
        ranges.append({"page": page, "start_line": start, "end_line": end})
        offset += len(content) + 1
    return ranges


def read_source_text(source_ref: dict, repository_root: Path = ROOT) -> str:
    """Read exactly the frozen regular/member/PDF reference; no corpus writes.

    Regular/member sha256 is the hash of the exact source bytes. PDF sha256
    identifies raw PDF bytes, while text_sha256 identifies the conversion.
    Member references additionally pin the containing archive's raw_sha256.
    """
    path = repository_root / source_ref["path"]
    encoding = source_ref.get("reader_encoding", "plain")
    if encoding == "tar-member":
        raw_sha = pin_file(path, repository_root)["sha256"]
        if raw_sha != source_ref["raw_sha256"]:
            raise ValueError(f"archive digest changed: {path}")
        with tarfile.open(path, "r:*") as archive:
            # getmember() scans to EOF and would reject an intact early member
            # of a truncated archive. Read only the exact pinned visible member.
            member = next((candidate for candidate in archive
                           if candidate.name == source_ref["archive_member"]), None)
            if member is None:
                raise ValueError("archive member unavailable")
            if not member.isfile() or member.size > MAX_TEXT_BYTES:
                raise ValueError("unsafe or oversized archive member")
            stream = archive.extractfile(member)
            if stream is None:
                raise ValueError("archive member unavailable")
            data = stream.read(MAX_TEXT_BYTES + 1)
        if sha_bytes(data) != source_ref["sha256"]:
            raise ValueError("archive member digest changed")
        text = decode_text(data)
    elif encoding == "pdf-text":
        if pin_file(path, repository_root)["sha256"] != source_ref["sha256"]:
            raise ValueError("PDF digest changed")
        text, conversion = _pdf_text(path)
        if conversion != source_ref.get("conversion"):
            raise ValueError("PDF conversion backend changed")
    else:
        data = path.read_bytes()
        if sha_bytes(data) != source_ref["sha256"]:
            raise ValueError(f"source digest changed: {path}")
        if encoding == "gzip-text":
            data = gzip.decompress(data)
            if len(data) > MAX_TEXT_BYTES:
                raise ValueError("oversized decoded source")
        text = decode_text(data)
    if sha_bytes(text.encode("utf-8")) != source_ref["text_sha256"]:
        raise ValueError(f"decoded text digest changed: {path}")
    if len(text.splitlines()) != source_ref["line_count"]:
        raise ValueError("source line count changed")
    return text


def regular_source(path: Path, relative: str, repository_root: Path) -> dict | None:
    if path.stat().st_size > MAX_TEXT_BYTES:
        return None
    data = path.read_bytes()
    if not _textual_tex(data):
        return None
    text = decode_text(data)
    return {**pin_file(path, repository_root), **text_properties(data),
            "role": source_role(relative, text), "reader_encoding": "plain",
            "root_document": bool(re.search(r"\\(?:documentclass|begin\s*\{document\})", text))}


def archive_sources(path: Path, repository_root: Path) -> tuple[list[dict], list[str]]:
    """Recover virtual TeX members without extracting or hashing ancillaries."""
    raw = pin_file(path, repository_root)
    rows, errors = [], []
    try:
        with tarfile.open(path, "r:*") as archive:
            for index, member in enumerate(archive):
                if index >= MAX_ARCHIVE_MEMBERS:
                    errors.append("archive_member_budget_exceeded")
                    break
                if not member.isfile() or not member.name.lower().endswith((".tex", ".ltx")):
                    continue
                if member.size > MAX_TEXT_BYTES:
                    errors.append("oversized_tex_member:" + member.name)
                    continue
                stream = archive.extractfile(member)
                data = stream.read(MAX_TEXT_BYTES + 1) if stream is not None else b""
                if not _textual_tex(data):
                    errors.append("nontext_tex_member:" + member.name)
                    continue
                text = decode_text(data)
                rows.append({"path": raw["path"], "archive_member": member.name,
                    "raw_sha256": raw["sha256"], "sha256": sha_bytes(data),
                    "bytes": len(data), **text_properties(data),
                    "reader_encoding": "tar-member", "role": source_role(member.name, text),
                    "root_document": bool(re.search(r"\\(?:documentclass|begin\s*\{document\})", text))})
        return rows, errors
    except (tarfile.TarError, OSError, EOFError, ValueError) as error:
        errors.append("archive_parse_failed:" + type(error).__name__)
    # Some e-print responses are a single compressed/plain TeX document.
    try:
        with path.open("rb") as stream:
            header = stream.read(2)
        if header == b"\x1f\x8b":
            with gzip.open(path, "rb") as stream:
                data = stream.read(MAX_TEXT_BYTES + 1)
            encoding = "gzip-text"
        else:
            data = path.read_bytes() if path.stat().st_size <= MAX_TEXT_BYTES else b""
            encoding = "plain"
        if data and len(data) <= MAX_TEXT_BYTES and b"\0" not in data:
            text = decode_text(data)
            if re.search(r"\\(?:documentclass|begin\s*\{document\})", text):
                rows.append({**raw, **text_properties(data), "decoded_bytes": len(data),
                             "reader_encoding": encoding, "role": "primary_tex",
                             "root_document": True})
                errors = ["single_document_eprint_not_tar"]
    except (OSError, EOFError, ValueError):
        pass
    return rows, errors


def catalog_snapshot(mirror: Path, repository_root: Path) -> tuple[dict, dict]:
    """SQLite is pinned advisory metadata, never the acquired denominator.

    immutable=1 guarantees no DB/WAL/SHM writes. It ignores a live WAL; reject
    nonempty WAL instead of reading a knowingly stale or incoherent snapshot.
    """
    path = mirror / "indexes/arxiv-corpus.sqlite"
    if not path.exists():
        return {}, {"status": "absent"}
    wal = Path(str(path) + "-wal")
    if wal.exists() and wal.stat().st_size:
        return {}, {"status": "excluded_nonempty_wal", "wal_bytes": wal.stat().st_size}
    before = pin_file(path, repository_root)
    uri = path.resolve().as_uri() + "?mode=ro&immutable=1"
    connection = sqlite3.connect(uri, uri=True)
    connection.row_factory = sqlite3.Row
    try:
        connection.execute("PRAGMA query_only=ON")
        connection.execute("BEGIN")
        papers = {row["paper_id"]: dict(row) for row in connection.execute(
            "SELECT paper_id,title,primary_category FROM papers WHERE arxiv_base_id LIKE '2609.%'")}
        for row in connection.execute(
            "SELECT paper_id,category FROM categories WHERE paper_id LIKE '2609.%' ORDER BY category"):
            papers.get(row["paper_id"], {}).setdefault("categories", []).append(row["category"])
        counts = {}
        for table, field in (("papers", "arxiv_base_id"), ("versions", "base_id"),
                             ("physical_dirs", "base_id")):
            counts[table] = connection.execute(
                f"SELECT count(*) FROM {table} WHERE {field} LIKE '2609.%'").fetchone()[0]
        acquisitions = [dict(row) for row in connection.execute(
            "SELECT acquisition_status,count(*) AS versions,count(DISTINCT base_id) AS bases "
            "FROM versions WHERE base_id LIKE '2609.%' GROUP BY acquisition_status")]
        indexed_paths = [row[0] for row in connection.execute(
            "SELECT path FROM physical_dirs WHERE base_id LIKE '2609.%'")]
        sync = [dict(row) for row in connection.execute(
            "SELECT watermark_id,lane,batch_status,watermark_value,updated_at FROM sync_state "
            "WHERE batch_status='in_progress'")]
        migrations = [dict(row) for row in connection.execute("SELECT * FROM schema_migrations ORDER BY version")]
    finally:
        connection.close()
    after = pin_file(path, repository_root)
    if before != after or (wal.exists() and wal.stat().st_size):
        raise RuntimeError("catalog changed during immutable read; retry with a coherent snapshot")
    return papers, {"status": "pinned_immutable_read_wal_empty", "database": before,
                    "counts": counts, "acquisition_status_counts": acquisitions,
                    "in_progress_sync_states": sync, "schema_migrations": migrations,
                    "indexed_path_basenames": sorted({Path(p).name for p in indexed_paths})}


def _metadata(directory: Path, base_id: str, catalog: dict) -> tuple[dict, list[str]]:
    md, structured, errors = "", {}, []
    if (directory / "metadata.md").exists():
        md = (directory / "metadata.md").read_text(encoding="utf-8", errors="replace")
    if (directory / "metadata.json").exists():
        try:
            structured = json.loads((directory / "metadata.json").read_text())
        except (OSError, ValueError):
            errors.append("metadata_json_unreadable")
    title = structured.get("title")
    if not title:
        heading = re.search(r"^#\s+(.+)$", md, re.M)
        if heading and heading[1].lower() not in {"metadata", "paper metadata"}:
            title = heading[1]
    category = structured.get("primary_category")
    categories = structured.get("categories") or []
    if not categories:
        categories = sorted(set(re.findall(r"\b(?:math|cs|stat|physics|q-bio|q-fin|econ)\.[A-Za-z-]+\b", md)))
    fallback = catalog.get(base_id, {})
    origin = "local_metadata"
    if not title:
        title = fallback.get("title")
        origin = "pinned_catalog_fallback" if title else "unresolved"
    return {"title": title, "categories": categories or fallback.get("categories", []),
            "primary_category": category or fallback.get("primary_category"),
            "metadata_origin": origin, "structured": structured, "md": md}, errors


def inspect_directory(directory: Path, repository_root: Path, catalog: dict) -> dict:
    match = ID_RE.fullmatch(directory.name)
    assert match is not None
    base, dirname_version = match[1], int(match[2]) if match[2] else None
    meta, errors = _metadata(directory, base, catalog)
    claims = {"dirname": dirname_version}
    structured = meta["structured"]
    claimed_id = structured.get("id")
    if isinstance(claimed_id, str) and ID_RE.fullmatch(claimed_id):
        identity = ID_RE.fullmatch(claimed_id)
        if identity[1] != base:
            errors.append("metadata_base_id_conflict")
        elif identity[2]:
            claims["metadata_id"] = int(identity[2])
    if isinstance(structured.get("version"), int) and structured["version"] > 0:
        claims["metadata_version"] = structured["version"]
    md_versions = sorted(set(int(v) for v in re.findall(re.escape(base) + r"v([1-9]\d*)", meta["md"])))
    if len(md_versions) == 1:
        claims["metadata_md"] = md_versions[0]
    elif md_versions:
        errors.append("metadata_md_multiple_versions")
    values = {v for v in claims.values() if v is not None}
    if len(values) > 1:
        errors.append("version_claim_conflict")
    version = dirname_version if dirname_version is not None else (next(iter(values)) if len(values) == 1 else None)
    assets = {"metadata": [], "source_archives": [], "pdfs": [], "html": []}
    sources, nonprimary, symlinks = [], [], []
    all_files = []
    for parent, dirs, files in os.walk(directory, followlinks=False):
        dirs[:] = sorted(d for d in dirs if not (Path(parent) / d).is_symlink())
        for name in sorted(files):
            path = Path(parent) / name
            if path.is_symlink():
                symlinks.append(os.path.relpath(path, repository_root))
            elif path.is_file():
                all_files.append(path)
    for path in all_files:
        rel = path.relative_to(directory).as_posix()
        suffix = path.suffix.lower()
        if rel in {"metadata.md", "metadata.json"}:
            assets["metadata"].append(pin_file(path, repository_root))
        if suffix in {".tex", ".ltx"}:
            row = regular_source(path, rel, repository_root)
            if row:
                sources.append(row)
                if row.get("embedded_nul_characters"):
                    errors.append("embedded_nul_in_text:" + rel)
            else:
                errors.append("nontext_or_oversized_tex:" + rel)
        elif suffix in {".sty", ".cls", ".bst", ".bbl", ".bib", ".dtx"}:
            nonprimary.append({"path": os.path.relpath(path, repository_root),
                               "bytes": path.stat().st_size, "role": "package_or_bibliography"})
        elif path.parent == directory and suffix == ".pdf":
            pin = pin_file(path, repository_root)
            if re.fullmatch(r"(?:plot|fig|figure|diagram|image)[-_ ]?\d+", path.stem, re.I):
                nonprimary.append({"path": pin["path"], "bytes": pin["bytes"], "role": "figure_pdf"})
                continue
            assets["pdfs"].append(pin)
            try:
                text, conversion = _pdf_text(path)
                if text.strip():
                    sources.append({**pin, **text_properties(text.encode("utf-8")),
                        "reader_encoding": "pdf-text", "role": "primary_pdf",
                        "conversion": conversion, "page_line_ranges": _page_ranges(text)})
                else:
                    errors.append("pdf_no_extractable_text:" + rel)
            except (ValueError, OSError, subprocess.SubprocessError) as error:
                errors.append("pdf_text_unavailable:" + rel + ":" + type(error).__name__)
        elif suffix in {".html", ".htm"} and path.parent == directory and path.name not in {"abs.html", "abstract.html"}:
            row = regular_source(path, rel, repository_root)
            if row:
                row["role"] = "primary_html"
                sources.append(row)
                assets["html"].append(pin_file(path, repository_root))
        if path.name in {"source.tar", "main.tex.gz-extracted"}:
            assets["source_archives"].append(pin_file(path, repository_root))
    primary_tex = [s for s in sources if s["role"] == "primary_tex"]
    if not primary_tex:
        for pin in assets["source_archives"]:
            recovered, archive_errors = archive_sources(repository_root / pin["path"], repository_root)
            sources.extend(recovered)
            errors.extend(archive_errors)
    primary = [s for s in sources if s["role"] in {"primary_tex", "primary_pdf", "primary_html"}]
    if any(s["role"] == "primary_tex" for s in primary):
        status = "tex_readable"
    elif any(s["role"] == "primary_pdf" for s in primary):
        status = "pdf_text_readable"
    elif any(s["role"] == "primary_html" for s in primary):
        status = "html_readable"
    elif assets["pdfs"]:
        status = "pdf_only_text_unavailable"
    elif assets["source_archives"]:
        status = "archive_only_unreadable"
    else:
        status = "metadata_only_not_acquired"
    if version is None:
        errors.append("version_unresolved")
    if symlinks:
        errors.append("symlinks_not_followed")
    return {"paper_id": f"{base}v{version}" if version is not None else base,
        "base_id": base, "version": version,
        "version_resolution": {"claims": claims, "method": "explicit_local_identity" if version is not None else "unresolved"},
        "title": meta["title"], "categories": meta["categories"],
        "primary_category": meta["primary_category"], "metadata_origin": meta["metadata_origin"],
        "source_dir": os.path.relpath(directory, repository_root),
        "source_files": sorted(sources, key=lambda s: (s["path"], s.get("archive_member", ""))),
        "assets": assets, "asset_status": status, "exceptional_states": sorted(set(errors)),
        "nonprimary_files": nonprimary, "ignored_symlinks": symlinks,
        "acquired": bool(primary or assets["source_archives"] or assets["pdfs"] or assets["html"])}


def _archive_digest(row: dict) -> str | None:
    pins = row["assets"]["source_archives"]
    return pins[0]["sha256"] if pins else None


def _canonical_key(row: dict) -> tuple:
    ranks = {"tex_readable": 5, "pdf_text_readable": 4, "html_readable": 3,
             "pdf_only_text_unavailable": 2, "archive_only_unreadable": 1}
    return (ranks.get(row["asset_status"], 0),
            any(s.get("root_document") for s in row["source_files"]),
            len(row["assets"]["metadata"]), len(row["source_files"]), row["source_dir"])


def canonicalize(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    groups = defaultdict(list)
    for row in rows:
        if row["acquired"]:
            groups[row["base_id"]].append(row)
    canonical, historical = [], []
    for base, group in sorted(groups.items()):
        # A digest-equal unversioned physical alias may inherit a single explicit
        # local version, but a latest URL or similar title never supplies a pin.
        for row in group:
            if row["version"] is None and _archive_digest(row):
                matches = {other["version"] for other in group if other["version"] is not None
                           and _archive_digest(other) == _archive_digest(row)}
                if len(matches) == 1:
                    row["version"] = next(iter(matches))
                    row["paper_id"] = f"{base}v{row['version']}"
                    row["version_resolution"]["method"] = "exact_archive_digest_alias"
                    row["exceptional_states"].remove("version_unresolved")
                elif len(matches) > 1:
                    row["exceptional_states"].append("digest_equal_multiple_versions")
        versions = defaultdict(list)
        for row in group:
            versions[row["version"]].append(row)
        known = [version for version in versions if version is not None]
        latest = max(known) if known else None
        selected = max(versions[latest], key=_canonical_key).copy()
        selected["aliases"] = [row for row in sorted(versions[latest], key=lambda x: x["source_dir"])
                               if row["source_dir"] != selected["source_dir"]]
        for alias in selected["aliases"]:
            alias["digest_equivalent"] = bool(_archive_digest(alias)
                                              and _archive_digest(alias) == _archive_digest(selected))
        selected["historical_versions"] = []
        for version in sorted((v for v in versions if v != latest), key=lambda v: -1 if v is None else v):
            record = max(versions[version], key=_canonical_key).copy()
            record["aliases"] = [r for r in versions[version] if r["source_dir"] != record["source_dir"]]
            record["ordering"] = "unresolved_not_asserted_older" if version is None else "older_local_version"
            historical.append(record)
            selected["historical_versions"].append({"paper_id": record["paper_id"], "version": version,
                "source_dir": record["source_dir"], "asset_status": record["asset_status"],
                "ordering": record["ordering"]})
        if latest is not None and None in versions:
            selected["exceptional_states"] = sorted(set(selected["exceptional_states"] + ["unresolved_distinct_version_retained"]))
        selected["selection_policy"] = "highest_explicit_local_version_then_richest_path; unresolved_version_not_guessed"
        canonical.append(selected)
    return canonical, historical


def _jsonl(rows: list[dict]) -> bytes:
    return b"".join((json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8") for row in rows)


def build_inventory(mirror: Path = MIRROR, repository_root: Path = ROOT) -> tuple[list[dict], list[dict], dict]:
    source_root = mirror / "sources/arxiv"
    names = sorted(p.name for p in source_root.iterdir()
                   if ID_RE.fullmatch(p.name) and p.is_dir() and not p.is_symlink())
    catalog, snapshot = catalog_snapshot(mirror, repository_root)
    physical = [inspect_directory(source_root / name, repository_root, catalog) for name in names]
    after = sorted(p.name for p in source_root.iterdir()
                   if ID_RE.fullmatch(p.name) and p.is_dir() and not p.is_symlink())
    if names != after:
        raise RuntimeError("corpus directory set changed during inventory; retry")
    canonical, historical = canonicalize(physical)
    all_pins = [pin for row in physical for pins in row["assets"].values() for pin in pins]
    for pin in all_pins:
        stat = (repository_root / pin["path"]).stat()
        if (stat.st_size, stat.st_mtime_ns) != (pin["bytes"], pin["mtime_ns"]):
            raise RuntimeError("asset changed during inventory: " + pin["path"])
    indexed = set(snapshot.pop("indexed_path_basenames", []))
    manifest = {"schema": SCHEMA,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "scope": "existing acquired top-level 2609.* bases in the local mirror; not all September submissions",
        "source_root": os.path.relpath(source_root, repository_root),
        "canonicalization": "highest explicit local version; exact raw archive-digest aliases; retain older and unresolved identities",
        "physical_directory_count": len(physical), "acquired_base_count": len(canonical),
        "physical_base_count": len({row["base_id"] for row in physical}),
        "historical_version_count": len(historical),
        "canonical_alias_count": sum(len(row["aliases"]) for row in canonical),
        "canonical_unresolved_version_count": sum(row["version"] is None for row in canonical),
        "unversioned_directory_count": sum(ID_RE.fullmatch(name)[2] is None for name in names),
        "canonical_asset_status_counts": dict(sorted(Counter(row["asset_status"] for row in canonical).items())),
        "physical_asset_status_counts": dict(sorted(Counter(row["asset_status"] for row in physical).items())),
        "canonical_source_role_counts": dict(sorted(Counter(s["role"] for row in canonical for s in row["source_files"]).items())),
        "physical_directories_unindexed_by_catalog": sorted(set(names) - indexed),
        "not_acquired_directories": [row for row in physical if not row["acquired"]],
        "catalog": snapshot,
        "inventory_sha256": sha_bytes(_jsonl(canonical)),
        "historical_versions_sha256": sha_bytes(_jsonl(historical)),
        "generator": pin_file(Path(__file__), repository_root),
        "protocols": [pin_file(repository_root / name, repository_root) for name in
                      ("AGENTS.md", "corpus-observatory.md") if (repository_root / name).exists()],
        "source_direction": pin_file(mirror / "2026-arxiv-corpus-direction.md", repository_root)
                            if (mirror / "2026-arxiv-corpus-direction.md").exists() else None,
        "guards": ["raw bytes remain authoritative; UTF-8 replacement and PDF text are derived readings",
                   "tex_readable means mechanically decodable source, not mathematically correct or proof-audited",
                   "primary_tex roles are logistical heuristics and may be corrected by append-only reader receipts",
                   "unversioned unique assets keep version=null and unversioned paper_id, never invented v1",
                   "PDF text conversion is not equation/diagram visual verification",
                   "SQLite metadata/acquisition flags do not determine source usability or the denominator"],
        "automatic_promotions": 0}
    return canonical, historical, manifest


def write_inventory(output: Path, canonical: list[dict], historical: list[dict], manifest: dict) -> None:
    paths = [output / name for name in ("inventory.jsonl", "historical-versions.jsonl", "inventory-manifest.json")]
    if any(path.exists() for path in paths):
        raise FileExistsError("frozen inventory already exists; do not silently overwrite evidence")
    output.mkdir(parents=True, exist_ok=True)
    paths[0].write_bytes(_jsonl(canonical))
    paths[1].write_bytes(_jsonl(historical))
    paths[2].write_text(json.dumps(manifest, sort_keys=True, ensure_ascii=False, indent=2) + "\n")


def load_effective_inventory(inventory_path: Path | None = None,
                             corrections_path: Path | None = None) -> list[dict]:
    """Apply append-only, frozen-inventory-bound source-usability corrections.

    The original JSONL and manifest stay immutable. Downstream reading should
    use this view, retain correction IDs, and never count partial-source rows
    as complete paper-structure readings.
    """
    inventory_path = inventory_path or ROOT / "literature/september-2026/inventory.jsonl"
    corrections_path = corrections_path or inventory_path.with_name("inventory-corrections.jsonl")
    raw = inventory_path.read_bytes()
    inventory_sha = sha_bytes(raw)
    rows = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
    by_id = {row["paper_id"]: row for row in rows}
    if len(by_id) != len(rows):
        raise ValueError("duplicate canonical inventory identity")
    if not corrections_path.exists():
        return rows
    applied = set()
    for line in corrections_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        correction = json.loads(line)
        if correction.get("schema") != "September2026InventoryCorrection-v1":
            raise ValueError("unsupported inventory correction schema")
        if correction["inventory_sha256"] != inventory_sha:
            raise ValueError("correction belongs to a different frozen inventory")
        identity = correction["correction_id"]
        if identity in applied:
            raise ValueError("duplicate inventory correction ID")
        applied.add(identity)
        row = by_id.get(correction["paper_id"])
        if row is None or row["base_id"] != correction["base_id"]:
            raise ValueError("correction paper/base binding mismatch")
        patch = correction["patch"]
        if set(patch) - {"source_files", "asset_status", "exceptional_states", "source_completeness"}:
            raise ValueError("correction exceeds source-usability scope")
        row.setdefault("frozen_inventory_asset_status", row["asset_status"])
        row.setdefault("frozen_inventory_exceptional_states", row["exceptional_states"])
        row.setdefault("inventory_corrections_applied", []).append(identity)
        row.update(patch)
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mirror", type=Path, default=MIRROR)
    parser.add_argument("--output", type=Path, default=ROOT / "literature/september-2026")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    canonical, historical, manifest = build_inventory(args.mirror)
    if args.write:
        write_inventory(args.output, canonical, historical, manifest)
    print(json.dumps({key: manifest[key] for key in
        ("acquired_base_count", "physical_directory_count", "canonical_alias_count", "historical_version_count",
         "canonical_unresolved_version_count", "canonical_asset_status_counts", "inventory_sha256")}, indent=2))


if __name__ == "__main__":
    main()
