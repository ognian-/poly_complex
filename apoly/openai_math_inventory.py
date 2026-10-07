"""Pin the local OpenAI math release without executing or changing its sources.

The catalogue supplies manuscript and family identities, not receiver-local
proof authority. Only reachable manuscript TeX is offered to source readers;
verification trees and unrelated companions remain availability metadata.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
import os
from pathlib import Path
import re
import subprocess

try:
    from .september_inventory import ROOT, decode_text, pin_file, regular_source, text_properties
except ImportError:
    from september_inventory import ROOT, decode_text, pin_file, regular_source, text_properties


SOURCE_ROOT = Path("/home/ogi-agent/github/openai/math")
OUTPUT = ROOT / "literature/october-2026-high-value"
COMMIT = "adc7f1241b42e322a6451854ab7e4b4c146bf78a"
SCHEMA = "October2026OpenAIMathInventory-v1"
ROOT_PREFERENCES = ("main.tex", "paper.tex", "manuscript.tex", "paper2.tex")
AVAILABILITY_ONLY_PARTS = {"tools", "provenance", "verification", "certificates"}


def relative(path: Path, repository_root: Path) -> str:
    return os.path.relpath(path, repository_root)


def text_ref(path: Path, repository_root: Path, role: str) -> dict:
    data = path.read_bytes()
    return {**pin_file(path, repository_root), **text_properties(data),
            "role": role, "reader_encoding": "plain"}


def uncomment(text: str) -> str:
    # Sufficient for dependency discovery; source bytes remain untouched.
    return re.sub(r"(?<!\\)%[^\n]*", "", text)


def parse_catalogue(source_root: Path) -> list[dict]:
    """Preserve catalogue order and balanced-parenthesis PDF path names."""
    disciplines = {}
    current_discipline = None
    for line in (source_root / "overview.tex").read_text().splitlines():
        section = re.match(r"\\cataloguesection\{([^}]+)\}", line)
        if section:
            current_discipline = section[1]
        family = re.match(r"\\resultentry\{(\d{3})\}", line)
        if family:
            disciplines[family[1]] = current_discipline
    lines = (source_root / "CONTENTS.md").read_text().splitlines()
    families, current, index = [], None, 0
    while index < len(lines):
        line = lines[index]
        family = re.match(r"\*\*(\d{3})\. (.*?)\*\*(.*)", line)
        if family:
            lean = re.search(r"\[Lean\]\(([^)]+)\)", line)
            current = {"family_id": family[1], "title": family[2],
                       "description": family[3].strip(), "catalogue_line": index + 1,
                       "discipline": disciplines[family[1]], "manuscripts": [],
                       "lean_scope_path": lean[1] if lean else None}
            families.append(current)
        elif line.startswith("&emsp;[") and "](preprints/" in line:
            if current is None:
                raise ValueError("manuscript before family")
            split = line.index("](preprints/")
            manuscript = {"title": line[len("&emsp;["):split],
                          "pdf_path": line[split + 2:line.rfind(")")],
                          "catalogue_line": index + 1}
            abstract = []
            cursor = index + 1
            while cursor < len(lines) and lines[cursor] != "</td>":
                abstract.append(lines[cursor])
                cursor += 1
            manuscript["abstract"] = "\n".join(abstract).strip()
            manuscript["abstract_start_line"] = index + 3
            manuscript["abstract_end_line"] = cursor
            current["manuscripts"].append(manuscript)
            index = cursor
        index += 1
    ids = [f["family_id"] for f in families]
    papers = [m["pdf_path"] for f in families for m in f["manuscripts"]]
    if len(ids) != 372 or len(set(ids)) != 372 or len(papers) != 722 or len(set(papers)) != 722:
        raise ValueError("unexpected catalogue denominator or duplicate identity")
    if any(not (source_root / path).is_file() for path in papers):
        raise ValueError("catalogued PDF missing")
    return families


def document_roots(directory: Path) -> list[Path]:
    roots = []
    for path in sorted((directory / "build").rglob("*.tex")):
        if path.is_symlink() or AVAILABILITY_ONLY_PARTS.intersection(path.relative_to(directory).parts):
            continue
        if re.search(r"\\begin\s*\{document\}", uncomment(decode_text(path.read_bytes()))):
            roots.append(path)
    return roots


def choose_root(directory: Path, pdf_path: Path, roots: list[Path]) -> Path:
    if not roots:
        raise ValueError(f"no manuscript TeX document: {directory}")
    # Prefer a PDF-stem match at the shallowest path, then established wrappers.
    exact = [p for p in roots if p.stem == pdf_path.stem]
    if exact:
        return min(exact, key=lambda p: (len(p.relative_to(directory).parts), str(p)))
    preference = {name: index for index, name in enumerate(ROOT_PREFERENCES)}
    return min(roots, key=lambda p: (preference.get(p.name, 99),
                                     len(p.relative_to(directory).parts), str(p)))


def resolve_local(name: str, source: Path, root_document: Path,
                  directory: Path, suffix: str) -> Path | None:
    name = name.strip()
    if not name or re.search(r"[\\#{}]", name) or Path(name).is_absolute():
        return None
    candidates = [source.parent / name, root_document.parent / name, directory / "build" / name]
    for candidate in candidates:
        if not candidate.suffix:
            candidate = candidate.with_suffix(suffix)
        candidate = candidate.resolve()
        if (candidate.is_relative_to(directory.resolve()) and candidate.is_file()
                and not candidate.is_symlink()):
            return candidate
    return None


def manuscript_sources(directory: Path, pdf_path: Path, repository_root: Path) -> tuple[list, list, dict]:
    roots = document_roots(directory)
    main = choose_root(directory, pdf_path, roots)
    queue, visited, files, bibliography, missing, pdf_parts = [main], set(), [], [], [], []
    external_support = []
    while queue:
        path = queue.pop(0)
        if path in visited:
            continue
        visited.add(path)
        ref = regular_source(path, path.relative_to(directory).as_posix(), repository_root)
        if ref is None:
            raise ValueError(f"unreadable manuscript TeX: {path}")
        ref["root_document"] = path in roots
        if path.parent.name == "tools" and "unicode" in path.stem:
            ref["role"] = "tex_support"
        files.append(ref)
        text = uncomment(decode_text(path.read_bytes()))
        inputs = re.findall(r"(?<!\\)\\(?:input|include)\s*\{([^}]+)\}", text)
        inputs += re.findall(r"(?<!\\)\\input\s+([^\s{}%]+)", text)
        for name in inputs:
            target = resolve_local(name, path, main, directory, ".tex")
            if target is not None and target.suffix in {".tex", ".ltx"}:
                queue.append(target)
            elif target is not None:
                bibliography.append(text_ref(target, repository_root, "tex_referenced_support"))
            elif re.fullmatch(r"glyphtounicode(?:-cmex|-cmr)?(?:\.tex)?", name):
                external_support.append({"source": relative(path, repository_root), "target": name,
                                         "role": "external-tex-font-glyph-support"})
            else:
                missing.append({"source": relative(path, repository_root), "command": "input/include", "target": name})
        for name in re.findall(r"\\(?:bibliography|addbibresource)(?:\[[^]]*\])?\s*\{([^}]+)\}", text):
            for item in name.split(","):
                target = resolve_local(item, path, main, directory, ".bib")
                if target is not None:
                    bibliography.append(text_ref(target, repository_root, "bibliography"))
                else:
                    missing.append({"source": relative(path, repository_root), "command": "bibliography", "target": item})
        # One released manuscript is a PDF wrapper around two TeX documents.
        for name in re.findall(r"(?<!\\)\\includepdf(?:\[[^]]*\])?\s*\{([^}]+)\}", text):
            target = resolve_local(name, path, main, directory, ".pdf")
            tex_name = str(Path(name).with_suffix(".tex"))
            tex = resolve_local(tex_name, path, main, directory, ".tex")
            if tex is not None:
                queue.append(tex)
                pdf_parts.append({"target": name, "pdf_available": target is not None,
                                  "tex_path": relative(tex, repository_root)})
            elif target is not None:
                pdf_parts.append({"target": name, "pdf_available": True, "tex_path": None})
            else:
                missing.append({"source": relative(path, repository_root), "command": "includepdf", "target": name})
    bibliography = list({ref["path"]: ref for ref in bibliography}.values())
    files.sort(key=lambda ref: ref["path"])
    bibliography.sort(key=lambda ref: ref["path"])
    alternatives = [{"path": relative(path, repository_root), "bytes": path.stat().st_size,
                     "role": "unselected_standalone_tex_available_not_separate_paper"}
                    for path in roots if path not in visited]
    return files, bibliography, {"root": relative(main, repository_root),
        "discovery": "static-input-include-bibliography-and-includepdf-reachability",
        "unresolved_inputs": missing, "external_tex_support": external_support,
        "included_pdf_parts": pdf_parts,
        "additional_variants": alternatives}


def source_dependencies(text: str, family_ids: set[str]) -> list[dict]:
    dependencies = []
    for match in re.finditer(r"\bresult(?:s)?\s+(\d{3})\b", text, re.I):
        target = match[1]
        if target in family_ids:
            dependencies.append({"family_id": target, "relation": "catalogue_explicit_result_reference",
                                 "source_excerpt": text[max(0, match.start()-60):match.end()+110]})
    return dependencies


def availability(directory: Path) -> dict:
    counts = Counter()
    code_paths, tree_paths = [], set()
    for path in sorted(directory.rglob("*")):
        if not path.is_file() or path.is_symlink():
            continue
        rel = path.relative_to(directory).as_posix()
        counts[path.suffix.lower() or "extensionless"] += 1
        if path.suffix.lower() in {".py", ".cpp", ".hpp", ".lean", ".json", ".jsonl", ".tsv"}:
            code_paths.append({"path": rel, "bytes": path.stat().st_size})
        if AVAILABILITY_ONLY_PARTS.intersection(path.relative_to(directory).parts):
            for index, part in enumerate(path.relative_to(directory).parts):
                if part in AVAILABILITY_ONLY_PARTS:
                    tree_paths.add("/".join(path.relative_to(directory).parts[:index+1]))
    return {"file_extension_counts": dict(sorted(counts.items())),
            "author_code_or_data_files": code_paths, "availability_only_trees": sorted(tree_paths),
            "execution": "none", "interpretation": "supporting artifacts; not independent papers or verified mathematics"}


def build_inventory(source_root: Path = SOURCE_ROOT, repository_root: Path = ROOT) -> tuple[list, list, dict]:
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=source_root, check=True,
                            capture_output=True, text=True).stdout.strip()
    dirty = subprocess.run(["git", "status", "--porcelain=v1"], cwd=source_root, check=True,
                           capture_output=True, text=True).stdout
    if commit != COMMIT or dirty:
        raise ValueError("release baseline changed; start a new inventory version rather than overwriting evidence")
    catalogue = parse_catalogue(source_root)
    family_ids = {f["family_id"] for f in catalogue}
    formal = (source_root / "lean/formalization.yaml").read_text()
    formal_sources = set(re.findall(r"^    id: ../(preprints/.*)$", formal, re.M))
    release_refs = {name: text_ref(source_root / name, repository_root, "release_metadata")
                    for name in ("README.md", "CONTENTS.md", "overview.tex", "lean/formalization.yaml")}
    reasoning = {}
    for family_id, title, path in re.findall(r"^\| (\d{3}) \| \[([^]]+)\]\((reasoning_traces/[^)]+)\) \|",
                                            (source_root / "README.md").read_text(), re.M):
        asset = source_root / path
        reasoning[family_id] = {"title": title, "path": relative(asset, repository_root),
            "bytes": asset.stat().st_size, "role": "abridged-model-reasoning-summary-not-independent-paper",
            "execution": "none"}
    family_rows, inventory = [], []
    for family in catalogue:
        family_id = family["family_id"]
        scope_path = source_root / family["lean_scope_path"] if family["lean_scope_path"] else None
        scope_ref = text_ref(scope_path, repository_root, "claimed_formalization_scope") if scope_path else None
        scope_text = scope_path.read_text() if scope_path else None
        family_row = {"schema": "October2026OpenAIMathFamily-v1", "collection": "openai-math",
            "family_id": family_id, "git_commit": commit, "title": family["title"],
            "discipline": family["discipline"], "source_claimed_description": family["description"],
            "catalogue_ref": {**release_refs["CONTENTS.md"], "start_line": family["catalogue_line"],
                              "end_line": family["catalogue_line"]},
            "members": [], "source_claimed_dependencies": source_dependencies(family["description"], family_ids),
            "reasoning_summary_availability": reasoning.get(family_id),
            "claimed_verification": {"formalization_catalogue_scope": "Partial progress.",
                "formalization_catalogue_review_status": "unchecked", "lean_scope_ref": scope_ref,
                "lean_scope_text": scope_text, "execution": "none", "kernel_verified_here": False},
            "authority": "source_claimed", "automatic_promotions": 0}
        for manuscript in family["manuscripts"]:
            pdf = source_root / manuscript["pdf_path"]
            directory = pdf.parent
            readme = directory / "README.md"
            readme_text = readme.read_text()
            header = readme_text.split("## Citation", 1)[0]
            month = "(?:January|February|March|April|May|June|July|August|September|October|November|December)"
            date = re.search(r"\b(" + month + r" \d{1,2}, 2026|\d{1,2} " + month + r" 2026)\b", header)
            if not date:
                raise ValueError(f"manuscript date missing: {readme}")
            paper_id = f"openai-math:{family_id}:{directory.name}"
            files, bibliography, discovery = manuscript_sources(directory, pdf, repository_root)
            family_row["members"].append(paper_id)
            row = {"schema": SCHEMA, "collection": "openai-math", "paper_id": paper_id,
                "base_id": paper_id, "version": None, "source_version_resolution": None,
                "version_resolution": {"method": "pinned-git-commit-and-manuscript-path",
                                       "git_commit": commit, "arxiv_version_not_applicable": True},
                "family_id": family_id, "git_commit": commit, "manuscript_date": date[1],
                "manuscript_date_origin": "manuscript-readme-header",
                "title": manuscript["title"], "abstract": manuscript["abstract"], "authors": ["OpenAI"],
                "categories": [family["discipline"]], "primary_category": family["discipline"],
                "source_dir": relative(directory, repository_root), "acquired": True,
                "asset_status": "tex_readable", "source_files": files,
                "assets": {"pdfs": [pin_file(pdf, repository_root)],
                    "metadata": [text_ref(readme, repository_root, "manuscript_metadata")],
                    "bibliography": bibliography, "source_archives": [], "html": []},
                "catalogue_ref": {**release_refs["CONTENTS.md"],
                    "start_line": manuscript["catalogue_line"], "end_line": manuscript["abstract_end_line"]},
                "release_refs": release_refs, "metadata_origin": "pinned-local-release-catalogue-and-manuscript-readme",
                "aliases": [{"paper_id": "openai-math:path:" + manuscript["pdf_path"],
                             "source_dir": relative(directory, repository_root),
                             "kind": "catalogue-path-alias"}], "source_overlap": [],
                "additional_variants": discovery.pop("additional_variants"), "source_discovery": discovery,
                "supporting_artifact_availability": availability(directory),
                "claimed_verification": {"source_listed_in_formalization_catalogue": manuscript["pdf_path"] in formal_sources,
                    "family_scope_available": scope_ref is not None, "family_scope_ref": scope_ref,
                    "catalogue_scope": "Partial progress.", "catalogue_review_status": "unchecked",
                    "execution": "none", "kernel_verified_here": False},
                "source_claimed_dependencies": source_dependencies(manuscript["abstract"], family_ids),
                "authority": "source_claimed", "automatic_promotions": 0,
                "exceptional_states": (["static_tex_inputs_unresolved"] if discovery["unresolved_inputs"] else [])}
            # This dependency is named explicitly by the catalogue's abstract.
            cm_dependency = "The proof uses the companion theorem on the rational Hodge conjecture for CM abelian varieties."
            if cm_dependency in manuscript["abstract"]:
                cm_member = next(m for m in family["manuscripts"] if "for-CM-abelian-varieties" in m["pdf_path"])
                row["source_claimed_dependencies"].append({"paper_id": f"openai-math:{family_id}:{Path(cm_member['pdf_path']).parent.name}",
                    "relation": "catalogue_explicit_companion_dependency", "source_excerpt": cm_dependency})
            inventory.append(row)
        family_rows.append(family_row)
    if len({row["paper_id"] for row in inventory}) != 722:
        raise ValueError("manuscript identities collapsed")
    if len({row["assets"]["pdfs"][0]["sha256"] for row in inventory}) != 722:
        raise ValueError("unexpected byte-identical primary PDFs")
    final_commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=source_root, check=True,
                                  capture_output=True, text=True).stdout.strip()
    final_dirty = subprocess.run(["git", "status", "--porcelain=v1"], cwd=source_root, check=True,
                                 capture_output=True, text=True).stdout
    if final_commit != commit or final_dirty:
        raise ValueError("release changed while preparing inventory")
    summary = {"manuscripts": len(inventory), "families": len(family_rows),
        "primary_tex_refs": sum(len(row["source_files"]) for row in inventory),
        "manuscripts_with_unresolved_inputs": sum(bool(row["source_discovery"]["unresolved_inputs"]) for row in inventory),
        "formalization_catalogue_listed_manuscripts": sum(row["claimed_verification"]["source_listed_in_formalization_catalogue"] for row in inventory),
        "family_scope_docs": sum(row["claimed_verification"]["lean_scope_ref"] is not None for row in family_rows),
        "additional_standalone_tex": sum(len(row["additional_variants"]) for row in inventory),
        "automatic_promotions": 0}
    return inventory, family_rows, summary


def write_jsonl(path: Path, rows: list[dict]) -> None:
    data = b"".join((json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode() for row in rows)
    if path.exists():
        if path.read_bytes() != data:
            raise FileExistsError(f"refusing to rewrite pinned evidence: {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, default=SOURCE_ROOT)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    inventory, families, summary = build_inventory(args.source_root)
    if args.write:
        write_jsonl(args.output / "inventory-openai.jsonl", inventory)
        write_jsonl(args.output / "families.jsonl", families)
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()
