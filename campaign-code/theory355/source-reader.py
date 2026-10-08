#!/usr/bin/env python3
"""Bounded Theory355 source intake; local reads only, never downloads or promotes.

Run --write once to produce the advisory packet; --check verifies the frozen
packet against the same corpus bytes and campaign-local official snapshots.
Inclusive one-based anchors hash raw source bytes including line endings.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASELINE = "52bd98d4025c07a32714eeb6282bd5df09f7ed95"
BLIND_SHA = "d1d9581ab16d5c1c813e49143b15c7fa522bf07b9274f2ba858bee638ace22d0"
CREATED_UTC = "2026-10-08T03:51:26Z"
MIRROR = "../poly-assist/sources/arxiv/"


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def pin(path: str, expected: str | None = None) -> dict:
    data = (ROOT / path).read_bytes()
    digest = sha(data)
    if expected is not None and digest != expected:
        raise ValueError(f"Pinned input changed: {path}: {digest} != {expected}")
    return {"path": path, "sha256": digest, "bytes": len(data),
            "line_count": len(data.splitlines())}


PAPERS = [
    {
        "paper_id": "2609.16131v1", "title": "Schottky versus super Schottky in genus 4",
        "source_file": "Final_Schottky_genus4_submission.tex",
        "source_sha": "1684a38339f0afa2c5daa79268afd7ded796e8e8e4c62c3e7b1eba4f554c2896",
        "metadata_file": "metadata.json",
        "metadata_sha": "8b0a6d3dc63f7c0f9dcb1317d0d55ebf0d71774bfe3f763c1bf0853221cda772",
        "archive_sha": "5de4d5874002a3411f8636b54a3dc6e5512abf6db749f20d147626b24597964e",
        "authors": ["Ron Donagi", "Simone Noja"], "version": "v1 pinned mirror",
        "roles": ["exact-source", "geometric-atlas-adapter"],
        "anchors": [(915, 981, "explicit quadric smoothing, square-root splitting, deck transpose, cone ruling", True),
                    (983, 1003, "symmetric versus divided-antisymmetric coordinate extension", True)],
        "source_claim": "The displayed Q_u=X0X2-X1^2+uX3^2 splits into a Segre determinant after u=r^2. The deck involution transposes that matrix and exchanges rulings; at r=0 they specialize to the cone's single ruling.",
        "proof_mechanism": "Write the two off-diagonal Segre entries X1+rX3 and X1-rX3, then inspect the involution and central specialization.",
        "receiver": "Named complex projective family x0*x1+x2^2-s*x3^2=0 with s=t^2.",
        "adapter": "Over C set X0=x0, X2=x1, X1=i*x2, X3=i*x3, u=s, r=t. This identifies the displayed quadratic polynomial; the fixed cubic and spin curve are omitted target data, not transported conclusions.",
        "guards": ["Complex coefficients and 2 invertible; the coordinate adapter uses i.",
                   "For nonzero split parameter the matrix-coordinate map is invertible; its determinant has a factor t, so it is not a central-fibre Segre isomorphism.",
                   "The source's curve smoothness, spin lift and canonical normalization concern C_u=Q_u intersect G; they do not assert our total-family Picard or Chow group.",
                   "Divided antisymmetric coordinate (X01-X10)/(2r) extending regularly is an algebraic coordinate identity, not an integral homology half-projector."],
        "falsifier": "t=0 kills invertibility of the Segre-coordinate map. In Z^2 with deck swap, (1+deck)/2 applied to (1,0) is (1/2,1/2), outside the lattice.",
        "residual": "Integral local system, actual relative-cycle closures, Cartier versus Weil class, specialization map and scheme multiplicities need receiver-local derivations.",
        "reopening_condition": "A changed coefficient field, quadratic form, branch, relative divisor or total-space model requires a new adapter and singular-fibre audit.",
    },
    {
        "paper_id": "2609.20753v1", "title": "Quantum Entropy Contraction and Factorization from Hypercontractivity",
        "source_file": "HC_EC_AT.tex",
        "source_sha": "81d7f2f0655c56a2d25be5fd0a433ffd015cd863c369fe48fbf2ebd6074173a1",
        "metadata_file": "metadata.json",
        "metadata_sha": "4e32ca9f53d47958dcc67a3a6cfbacf341565cbf1ba608945db3a491c9b48042",
        "archive_sha": "0174ff6a457d9c45a8569869cb5a07afe417b032bde4d480ac14e7cafb04d32d",
        "authors": ["Li Gao", "Lijun Wang"], "version": "v1 pinned mirror",
        "roles": ["exact-source", "quantum-atlas-adapter"],
        "anchors": [(764, 823, "input-dependent fixed-algebra entropy, singular-state chain rule and convexity", True),
                    (829, 840, "AT from EC with arbitrary intersection expectation", True),
                    (319, 327, "primitive and nontrivial-fixed-algebra boundary reinspection", False)],
        "source_claim": "For two state-preserving conditional expectations, entropy is measured relative to the intersection expectation of the input. Their chain rule includes singular states, and convexity converts approximate tensorization to contraction of the average.",
        "proof_mechanism": "Nested expectations absorb one another; chain-rule entropy defects and convexity retain the common input-dependent reference. The converse EC-to-AT has factor 3/(2(1-eta)).",
        "receiver": "Actual M81 translation-average expectation E=(1/81) sum Ad(U_v), trace-dual equal to E, relative state E(rho).",
        "adapter": "With sigma=I/81, source standard Tr and density Tr rho=1 translate to tau=Tr/81 and tau-density a=81 rho. The logarithmic scaling cancels in D_tau(a||E(a))=D_Tr(rho||E(rho)).",
        "guards": ["Actual CP, unital, trace-preserving, idempotent, bimodule expectation and E*T=T*E=E must be supplied.",
                   "The source result averages two expectations. Our Gamma clock averages 81 translations; only the convexity/reference mechanism is proposed, with direct local proof required.",
                   "Source fixed-state HC entails scalar fixed space; the actual clock's fixed algebra has dimension81.",
                   "Any matrix amplification requires its own preserved expectation and uniform coefficient; no complete HC result is supplied here."],
        "falsifier": "The Fourier rank-one fixed projection is invariant and has positive entropy to I/81, while its entropy to E(rho)=rho is zero. Scalar primitive contraction therefore has the wrong receiver.",
        "residual": "Actual support, production, rates and decay are proved independently in the clock lane; this selected passage is compatible evidence, not that proof's dependency.",
        "reopening_condition": "A different fixed algebra, nontracial density, average of expectations, or complete-relative target changes the guard tuple.",
    },
    {
        "paper_id": "2609.15902v1", "title": "Relative Entropy Decay via BKM coercivity for Quantum Markov Semigroups",
        "source_file": "main.tex",
        "source_sha": "e2c4a5492451199b90ce89758684644fff509ddcc4237f106c97ce59f2c541c6",
        "metadata_file": "metadata.json",
        "metadata_sha": "bdd783e67a9a9fe6f3a74f7472054deb050bf492f5c70af15a0e790c9cb675c4",
        "archive_sha": "70689d14e733e23357526750116df0a904cbf0a406bb5ea88d976bcdc188dd1e",
        "authors": ["Li Gao", "Jingyu Guo"], "version": "v1 pinned mirror",
        "roles": ["exact-source", "quantum-atlas-adapter", "orthogonal-surprise"],
        "anchors": [(418, 466, "faithful asymptotic expectation and fixed-algebra guards", True),
                    (580, 640, "support, conditional entropy, faithful production, factor2 normalization", True),
                    (2448, 2600, "nonprimitive M3 positive KMS gap but zero MLSI hostile", True)],
        "source_claim": "Relative entropy to the faithful asymptotic expectation is finite under its comparison bound. For faithful states production uses the generator and logarithmic defect; the convention EP>=2alpha D gives exp(-2alpha t) decay. An explicit nonprimitive KMS-symmetric M3 example has positive KMS gap and zero MLSI.",
        "proof_mechanism": "Keep the input's invariant reference E_*rho; differentiate entropy on faithful states. The hostile uses a rectangular corner accessible at an endpoint and a faithful small perturbation whose production/entropy ratio tends to zero.",
        "receiver": "Actual trace-preserving finite Gamma semigroup on M81 with nontrivial E, production bound from an explicit positive Doeblin component.",
        "adapter": "Source generator sign is P_t=exp(t L); receiver uses T_u=exp(-u K). Thus source L=-K. A receiver EP>=c D translates to alpha>=c/2 in this source convention.",
        "guards": ["The long-time limit must exist and be a faithful conditional expectation; faithfulness of a map differs from faithfulness of every input state.",
                   "Relative-entropy finiteness requires support(rho) subset support(E_*rho); faithful-input differentiation does not automatically give a finite derivative at singular input.",
                   "KMS gap, GNS gap, BKM coercivity and a Doeblin component are different premises.",
                   "The M3 counterexample is nontracial and not GNS-symmetric, so it does not contradict the trace-random-unitary receiver's direct proof."],
        "falsifier": "Source W=[[0,1/sqrt2,0],[sqrt2,0,0],[0,0,1]] has fixed algebra CP+CQ and KMS gap (9-sqrt73)/8>0, while its endpoint quotient tends to zero and MLSI vanishes.",
        "residual": "No generic gap-to-MLSI theorem is admitted. Root's c*=81q4 and rational lower bound arise from actual kernel positivity, with independent convexity/Klein proof.",
        "reopening_condition": "A changed order cone, reference state, conditional expectation, generator variance or disappearance of the Doeblin component reopens the entropy obligation.",
    },
    {
        "paper_id": "1911.08930v3", "title": "Prelog Chow rings and degenerations",
        "source_file": "PrelogChowRingsRevision.tex",
        "source_sha": "3f9e556bf43e88ed0a7edbfcc3e13b650a86b270dced204bab32dd74ed41fa21",
        "metadata_file": "metadata.md",
        "metadata_sha": "d6e6973b55438cc891f8f2ea2bf66df9d5bf62da42b6f5ed960a3fb2bc6675ae",
        "archive_sha": "bd27d94f818fa5b0fa31bf1d2e587481d8b54e37eb86206ec73398573574e1b2",
        "authors": ["Christian Böhning", "Hans-Christian Graf von Bothmer", "Michel van Garrel"],
        "version": "v3 directory; metadata unversioned, TeX date today; exact bytes only, revision ambiguity inherited",
        "roles": ["exact-source", "geometric-atlas-adapter", "historical-reopening"],
        "anchors": [(628, 636, "new degeneration-to-normal-cone example", True),
                    (545, 606, "inherited Cartier specialization, snc/regular guards and singular-total hostile", False),
                    (641, 669, "inherited ramified rational division and saturation reinspection", False)],
        "source_claim": "Integral prelog specialization assumes a regular total space and reduced snc central fibre. Ramified base change from that setup instead gives rational Cartier division and saturated landing after torsion quotient. A degeneration-to-normal-cone example specializes the hyperplane class to its compatible pair.",
        "proof_mechanism": "Intersect closure cycles with the actual Cartier central divisor and, under semistability, individual Cartier components. On ramified total spaces first multiply Q-Cartier components, then divide rationally.",
        "receiver": "Actual quadric family and its split ramified family; ordinary Chow specialization is distinct from prelog landing.",
        "adapter": "Only principal-Cartier central-fibre specialization is proposed for the explicit closures. The cone is irreducible and singular, hence not snc; after s=t^2 the total space has a node at the vertex.",
        "guards": ["The source's original degeneration is strictly semistable before its ramified theorem; ramifying an arbitrary cone smoothing does not meet this premise.",
                   "Original total space regularity does not make the singular rank3 central fibre snc.",
                   "Scheme cycle multiplicity uses local lengths; the double line cut by a hyperplane cannot be replaced by its reduced support.",
                   "Q-Cartier division and saturation modulo torsion never produce an integral inverse or an integral eigenspace splitting."],
        "falsifier": "Central Q0 cone fails smooth-component snc condition despite regular original total space. The split total space is singular at x0=x1=x2=t=0 in the x3=1 chart.",
        "residual": "A semistable modification with cycle tracking remains a successor frontier; it is not supplied by these source passages.",
        "reopening_condition": "Supply an actual semistable model and proper comparison retaining branch, ramification lengths and coefficients.",
    },
    {
        "paper_id": "0810.4896v3", "title": "Vanishing cycle sheaves of one-parameter smoothings and quasi-semistable degenerations",
        "source_file": "main.tex",
        "source_sha": "00d3e87dcb181bc2926625a319917fe5517a451fe3dcfae145debe288b88a566",
        "metadata_file": "metadata.md",
        "metadata_sha": "83d13bb5fbcf3fc1fbe00e2323bdd823901986b4abad7f28f77fcd591a056d1d",
        "archive_sha": "b8e59540d9e67014dab1bbb101ef51510353ccdce512af5bc492574e4694793a",
        "authors": ["Alexandru Dimca", "Morihiko Saito"], "version": "v3 pinned mirror",
        "roles": ["historical-reopening", "orthogonal-surprise", "geometric-atlas-adapter"],
        "anchors": [(450, 485, "rational Lefschetz-pencil hypotheses and minus1 local monodromy", True),
                    (1324, 1385, "rational universal-hyperplane setup and invariant/vanishing orthogonal decomposition", True)],
        "source_claim": "The selected Lefschetz-pencil discussion works with rational cohomology, identifies the vanishing-cycle local monodromy eigenvalue as -1 in the specified parity, and splits invariant from vanishing cohomology orthogonally.",
        "proof_mechanism": "Picard–Lefschetz and hard Lefschetz in the smooth-projective hyperplane setting; the surrounding mixed-Hodge-module construction uses Q coefficients.",
        "receiver": "Z^2 ruling lattice with deck swap, invariant class H=L1+L2 and anti-invariant delta=L1-L2.",
        "adapter": "The explicit deck and lattice proof are receiver-local. The historical rational decomposition is a comparison question and coefficient guard; no pencil theorem is transported to our single-parameter family.",
        "guards": ["Smooth complex projective ambient, very ample hyperplane family and actual Lefschetz setup must be supplied for the source theorems.",
                   "Rational orthogonal decomposition does not assert Z-direct sum.",
                   "Invariant and vanishing subspaces are topology; no algebraic-cycle, Picard or Chow inverse follows.",
                   "A finite-order monodromy eigenvalue -1 requires the base-change/branch convention; unipotent logarithm N is not nonzero here."],
        "falsifier": "Z H + Z delta has determinant -2 in the ruling basis, hence index2. L1=(H+delta)/2 exists rationally but not as an integral combination of H,delta.",
        "residual": "A general nearby-cycle or integral Clemens–Schmid adapter remains absent; the packet supports only the coefficient distinction.",
        "reopening_condition": "Supply a new integral lattice theorem, semistable model or nearby-cycle receiver retaining torsion and polarization.",
    },
]

OFFICIAL = [
    ("02RX", "fc18199c082cb97a90933ba5d24e19a924bf30c479806f2f39edfd92899052b5", "02RX",
     "Localization", "For X locally of finite type over the dimension-function base, U open and Y=X minus U reduced closed, CH_k(Y) -> CH_k(X) -> CH_k(U) -> 0 is exact.",
     "At Spec C take delta=0; U={x1!=0} is A2 and reduced complement is ruling L=P1. This reduced complement is not the scheme divisor x1=0, which has multiplicity2."),
    ("02S2", "c9947bf3a5e285a328ccde3ab455c7aa37723c513f8c552b3271bf24b9e7bf7b", "02S2",
     "Proper pushforward preserves rational equivalence", "A proper map between schemes locally of finite type over the dimension-function base takes rationally equivalent cycles to rationally equivalent cycles.",
     "The closed immersion Q0 -> P3 is proper; its ruling pushes to a projective line. This is the required degree detector, with dimension1 cycle grading retained."),
    ("02TX", "cae2c878ac1e2e5c1e0b6d8b63d3d15c5a260f9911ca1afede7e4be32488f59f", "02TX",
     "Projective bundle formula", "For finite locally free rank r E on X locally of finite type over the dimension-function base, the sum of CH_(k+i)(X), i=0,...,r-1, identifies with CH_(k+r-1)(P(E)) using flat pull and powers of c1(O(1)).",
     "Set X=Spec C, r=4 and k=-2: CH1(P3)=Z, generator a line. This upgrades generated-by-L to infinite cyclic in combination with localization and proper pushforward."),
    ("0BE8", "b052b37ac5dee5432e33498c40338ba5c41b671783b906d094930022e745a22c", "0BE8",
     "Normal Picard-to-Weil injection", "For a locally Noetherian integral normal scheme X, the map Pic(X) -> Cl(X) is injective.",
     "Q0 is projective, integral and Noetherian; vertex chart is C[p2,pq,q2]=C[p,q]^(plus/minus1), normal, and other charts are smooth. Cartier membership still needs the local ideal test; injection supplies no surjectivity."),
    ("02RV", "c8eb77b6b0f9eadae3f149acf6d03c617ff3fdceedc241eeaa88d67bba7e7fa6", "02RW",
     "Rational equivalence definition", "For locally finite collections of integral (k+1)-dimensional closed subschemes, sums of their pushed principal divisors define rational equivalence on k-cycles.",
     "Each irreducible curve in A2 is a height1 prime of C[z,w], hence is principal by UFD; its principal divisor witnesses CH1(A2)=0 directly. This is a receiver argument from the definition, not an unverified homotopy-invariance import."),
]


def source_packet() -> dict:
    inherited = json.loads((ROOT / "theory354-source-packet.json").read_text())
    old = {s["paper_id"]: s for s in inherited["sources"]}
    papers = []
    total_lines = 0
    for definition in PAPERS:
        item = {k: v for k, v in definition.items()
                if k not in {"source_file", "source_sha", "metadata_file", "metadata_sha", "archive_sha", "anchors"}}
        folder = MIRROR + definition["paper_id"] + "/"
        source = pin(folder + "source/" + definition["source_file"], definition["source_sha"])
        raw_lines = (ROOT / source["path"]).read_bytes().splitlines(keepends=True)
        anchors = []
        for start, end, purpose, fresh in definition["anchors"]:
            if not (1 <= start <= end <= len(raw_lines)):
                raise ValueError("invalid selected passage")
            selected = b"".join(raw_lines[start - 1:end])
            prior_intervals = [(a["start_line"], a["end_line"]) for a in old.get(item["paper_id"], {}).get("source", {}).get("anchors", [])]
            overlaps = any(max(start, a) <= min(end, b) for a, b in prior_intervals)
            if fresh and overlaps:
                raise ValueError(f"Fresh passage overlaps inherited packet: {item['paper_id']}")
            total_lines += end - start + 1
            anchors.append({"start_line": start, "end_line": end, "purpose": purpose,
                            "fresh_selected_passage": fresh, "overlaps_theory354_selected_passage": overlaps,
                            "passage_bytes": len(selected), "passage_sha256": sha(selected),
                            "digest_convention": "raw bytes with original line endings; inclusive one-based interval"})
        source["anchors"] = anchors
        item.update(source=source, metadata=pin(folder + definition["metadata_file"], definition["metadata_sha"]),
                    archive=pin(folder + "source.tar", definition["archive_sha"]),
                    official_url="https://arxiv.org/abs/" + item["paper_id"],
                    authority="advisory-source-scoped", reading_depth="selected passages only; no full absorption",
                    seen_in_theory354_source_packet=item["paper_id"] in old,
                    first_origin="no repository-wide or discovery-first claim; compare only frozen Theory354 selected passages")
        papers.append(item)

    standards = []
    for tag, expected, article_id, title, premise, receiver in OFFICIAL:
        path = f"campaign-code/theory355/primary-sources/stacks-{tag}.html"
        metadata_path = f"campaign-code/theory355/primary-sources/stacks-{tag}-metadata.json"
        source = pin(path, expected)
        raw = (ROOT / path).read_text()
        match = re.search(r'<article class="env-(?:lemma|definition)" id="' + article_id + r'">[\s\S]*?</article>', raw)
        if not match:
            raise ValueError(f"Official theorem article missing: {tag}")
        selected_html = match.group(0).encode()
        rendered = html.unescape(re.sub(r"<[^>]+>", "", match.group(0))).strip().encode()
        source["anchors"] = [{"html_article_id": article_id,
                              "start_line": raw[:match.start()].count("\n") + 1,
                              "end_line": raw[:match.end()].count("\n") + 1,
                              "passage_sha256": sha(selected_html), "passage_bytes": len(selected_html),
                              "selected_rendered_text_sha256": sha(rendered),
                              "digest_convention": "exact HTML article UTF8 bytes; rendered removes HTML tags, unescapes entities, strips edge whitespace"}]
        metadata = pin(metadata_path)
        standards.append({"tag": tag, "title": title, "official_url": f"https://stacks.math.columbia.edu/tag/{tag}",
                          "source": source, "metadata": metadata,
                          "version": "official live page retrieved 2026-10-08; exact fetched bytes pinned, no Stacks commit assigned",
                          "source_premise": premise, "receiver_application": receiver,
                          "authority": "source-verified standard premise; receiver proof still manually adjudicated",
                          "guards": ["Spec C satisfies the source dimension-function base for Chow premises.",
                                     "Integral, locally Noetherian, normal are required specifically for Pic-to-Cl injection."],
                          "full_source_read": False, "automatic_promotions": 0})
    return {
        "schema": "Theory355SourcePacket-v1", "campaign": "Theory355", "created_utc": CREATED_UTC,
        "baseline_commit": BASELINE, "authority": "advisory-source-scoped", "automatic_promotions": 0,
        "mirrors_read_only": True,
        "roles": ["fresh bounded exact-source reader", "atlas-adapter reader", "orthogonal-surprise and historical-reopening reader"],
        "blind_packet": dict(pin("theory355-blind-halo.json", BLIND_SHA), frozen_before_corpus=True),
        "inherited_source_packet": pin("theory354-source-packet.json"),
        "exposure_boundary": "Blind sentinel was frozen before this reader began; paper selections informed mathematics only afterward.",
        "first_origin_boundary": "Root derived the explicit receivers independently. Matching source mechanisms are advisory challenges; no first-origin, full-paper absorption or automatic transport is claimed.",
        "conditioned_followup": {"question": "Does the selected quadric source also produce a small resolution with a self-deck lift?",
                                 "inspected_source": "2609.16131v1", "bounded_scan": "small.resol|resolution|blow.up|incidence|kernel|cokernel|ruling in the pinned TeX, with adjacent lines1023-1044 inspected",
                                 "outcome": "No geometric incidence resolution passage was selected. Adjacent kernel language denotes a Szegő sheaf kernel. This is bounded reading debt, not a source-wide absence proof.",
                                 "receiver": "root's kernel-line incidence small resolution and proposed deck lift",
                                 "reopening_condition": "A named geometric resolution passage or new receiver-local construction; direct path witnesses remain independent mathematics."},
        "distinct_paper_count": len(papers), "selected_source_count": len(papers),
        "official_standard_premise_count": len(standards),
        "reading_budget": {"papers": 5, "selected_raw_line_count_with_reinspection": total_lines,
                           "deep_read_whole_papers": 0, "official_selected_articles": 5},
        "sources": papers, "official_standard_premises": standards,
        "contracts": [
            {"mechanism_id": "quadratic-split-cover-deck-ruling", "capability": "research-recipe", "source": "2609.16131v1:915-1003", "target_guard": "actual complex quadratic polynomial and t2=s cover", "cheapest_probe": "exact coordinate substitution and deck matrix transpose", "missing_output": "integral cycles and specialization derived locally"},
            {"mechanism_id": "conditional-entropy-fixed-reference-convexity", "capability": "research-recipe", "source": "2609.20753v1:764-823", "target_guard": "actual trace expectation and a convex combination preserving it", "cheapest_probe": "E T=T E=E and explicit positive uniform component", "missing_output": "production and singular-support receiver proof"},
            {"mechanism_id": "cartier-specialization-before-prelog", "capability": "research-recipe", "source": "1911.08930v3:545-606", "target_guard": "principal Cartier fibre for Chow; regular total and snc fibre only for prelog", "cheapest_probe": "central Jacobian, line scheme length, and ramified total Jacobian", "missing_output": "semistable-model comparison"},
            {"mechanism_id": "rational-splitting-integral-index-guard", "capability": "structural-analogy", "source": "0810.4896v3:1357-1373", "target_guard": "rational cohomology is not the integral receiver", "cheapest_probe": "determinant of H,delta in ruling basis", "missing_output": "general integral nearby-cycle producer"},
        ],
        "exact_controls": {"scope": "No broad mathematical replay; source anchors, input pins, inherited-overlap audit and theorem article presence checked.",
                           "coefficient_hostiles": ["integral half-projector rejected", "rank3 cone fails snc", "positive KMS gap alone fails MLSI in M3"],
                           "receiver_proof_dependency": "Entropy lane reconstructs convexity and Klein; geometry lane uses explicitly matched standard premises."},
        "bounded_unread_debt": ["Most of all five papers remains unread; no full absorption or absence theorem.",
                               "Prelog metadata version ambiguity is inherited, with exact bytes pinned.",
                               "No integral Clemens–Schmid, semistable modification or global cycle compiler.",
                               "No complete relative HC theorem or numeric matrix-log/Gamma evaluator.",
                               "No standing benchmark hard gate is discharged by this source packet."],
        "producer": dict(pin("campaign-code/theory355/source-reader.py"), writes=["theory355-source-packet.json", "theory355-source-reading.md"], network_access=False),
    }


def reading(packet: dict) -> str:
    lines = ["# Theory355 — bounded source reading", "", "Authority: advisory, source scoped. Automatic promotions: 0. The root agent alone adjudicates.", "",
             f"Baseline `{BASELINE}`; blind packet SHA-256 `{BLIND_SHA}` was frozen before this source lane.", "",
             "Five research papers and five official standard-premise articles were selected. The mirror under `../poly-assist` was read only. Raw source and metadata paths, complete-file digests, inclusive passage digests, hypotheses, adapters, falsifiers and residuals are in `theory355-source-packet.json`. No complete paper was absorbed.", "",
             "## Exact receiver challenges", ""]
    for item in packet["sources"]:
        lines += [f"### {item['paper_id']} — {item['title']}", "", f"[Primary paper]({item['official_url']}). Version: {item['version']}. Selected anchors: " + ", ".join(f"{a['start_line']}–{a['end_line']} ({'fresh passage' if a['fresh_selected_passage'] else 'inherited reinspection'})" for a in item['source']['anchors']) + ".", "", item["source_claim"], "", "Receiver and adapter: " + item["adapter"], "", "Guards:", ""]
        lines += ["- " + guard for guard in item["guards"]]
        lines += ["", "Cheapest falsifier: " + item["falsifier"], "", "Residual: " + item["residual"], ""]
    lines += ["## Official geometry premises", "",
              "These are separate standard inputs, excluded from the five-paper count. Each fetched official HTML page and its retrieval metadata is frozen under `campaign-code/theory355/primary-sources/`; the selected HTML article and rendered text have separate digests. No upstream corpus file was changed.", ""]
    for item in packet["official_standard_premises"]:
        lines += [f"- [Stacks {item['tag']}]({item['official_url']}), {item['title']}: {item['source_premise']} Receiver: {item['receiver_application']}"]
    lines += ["", "## Coefficient and authority boundary", "",
              "The local ruling basis gives H=L1+L2 and delta=L1-L2. Their lattice has index2; it becomes all of the space only after rationalization. The historical rational invariant/vanishing decomposition cannot erase this index. Separately, specialization sends each explicit ruling closure to the cone ruling, while a hyperplane restricts with double-line multiplicity. Picard, Weil, Chow and cohomology receivers remain distinct.", "",
              "The source quantum normalization EP>=2alpha D makes a receiver EP>=cD correspond to alpha>=c/2. The direct clock proof uses its actual expectation, support(E rho), convexity/Klein and explicit positive Doeblin component. The source M3 example prevents replacing those premises by a generic positive KMS gap. Scalar fixed-state entropy remains the inherited wrong receiver.", "",
              "The original quadric total space is regular, but its cone central fibre is not snc. The square-root base change creates a singular total space. Ordinary Cartier-fibre Chow specialization is available only after its own premises are matched; neither prelog landing nor integral saturated inversion follows.", "",
              "New passages in 2609.20753v1 and the normal-cone example in 1911.08930v3 are marked relative to the frozen Theory354 source packet. New selection of a mirrored paper is not a repository-wide first-origin claim. The explicit family and entropy receivers were derived independently by the mathematics lanes; matching literature strengthens the guard audit.", "",
              "A conditioned scan of the selected quadric source did not provide a geometric kernel/cokernel small-resolution construction. Its adjacent kernel terminology concerns the Szegő sheaf. The root's node incidence charts and deck-lift path test remain receiver-local work; this scan is bounded reading debt, not a proof that no source exists.", "",
              "Remaining debt: unread paper regions, prelog exact-version ambiguity, a semistable model with integral cycle tracking, general integral nearby cycles, complete relative norm estimates, and all native standing-client interfaces. No atlas, grammar or current-search file was mutated by this lane.", "",
              "Reproduction: `python campaign-code/theory355/source-reader.py --check`. This is an offline pin/anchor/chronology audit, not a theorem checker.", ""]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    packet = source_packet()
    out = json.dumps(packet, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    note = reading(packet)
    if args.write:
        (ROOT / "theory355-source-packet.json").write_text(out)
        (ROOT / "theory355-source-reading.md").write_text(note)
    else:
        if (ROOT / "theory355-source-packet.json").read_text() != out:
            raise ValueError("Frozen source packet differs; do not silently rewrite")
        if (ROOT / "theory355-source-reading.md").read_text() != note:
            raise ValueError("Frozen source reading differs; do not silently rewrite")
    print(json.dumps({"passed": True, "authority": packet["authority"], "automatic_promotions": 0,
                      "papers": 5, "official_standard_premises": 5,
                      "selected_raw_line_count": packet["reading_budget"]["selected_raw_line_count_with_reinspection"],
                      "packet_sha256": sha(out.encode()), "reading_sha256": sha(note.encode())}, sort_keys=True))


if __name__ == "__main__":
    main()
