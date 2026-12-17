#!/usr/bin/env python3
"""Zero-dependency verifier for Atlas3DSS/atlas-maker-preregistration.

Validates:
  1. Verbatim Apache-2.0 LICENSE SHA-256.
  2. Strict RFC-8259 JSON and unrun/honesty invariants on PREREG-01..03.
  3. Exact 41-folder modality-stratified registry structure (maps flat/projected,
     tokenizers flat/projected, bridgers/collars/lenses, samples human_ab,
     samples hardcore_linguistics).
  4. Execution of all 41 folder `artifact.py` scripts under `-B -W error` +
     strict 4-state epistemic partition (VERIFIED_REPRODUCIBLE / FAILED /
     HYPOTHESIZED / NEEDS_LOCAL_CONTEXT_TRIAL) with zero unrun-as-verified leaks.
  5. Zero PII/path/hostname/internal-receipt leaks across ALL files (including
     SHA256SUMS.txt).
  6. Exact SHA256SUMS.txt coverage and byte-exact verification.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

from atlas_registry import EPISTEMIC_STATES, load_and_validate_registry

ROOT = Path(__file__).resolve().parent
PREREG_DIR = ROOT / "preregistrations"
APACHE_2_SHA256 = "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"

MODALITIES = (
    "text",
    "audio_speech",
    "image",
    "video",
    "geometry_3d_spatial",
    "code_symbolic_math",
    "multimodal_joint",
)

EXPECTED_ARTIFACT_FOLDERS = (
    [f"maps/flat/{m}" for m in MODALITIES]
    + [f"maps/projected/{m}" for m in MODALITIES]
    + [f"tokenizers/flat/{m}" for m in MODALITIES]
    + [f"tokenizers/projected/{m}" for m in MODALITIES]
    + [
        "bridgers_collars_lenses/bridgers",
        "bridgers_collars_lenses/collars",
        "bridgers_collars_lenses/lenses",
    ]
    + [f"samples/human_ab/{m}" for m in MODALITIES]
    + [
        "samples/hardcore_linguistics/phonetics_prosody",
        "samples/hardcore_linguistics/morphology_typology",
        "samples/hardcore_linguistics/orthography_tokenizer_seams",
    ]
)

REQUIRED_DOCS = (
    "README.md",
    "ACKNOWLEDGEMENTS.md",
    "MATHEMATICAL_LINEAGE.md",
    "ATLAS_CARTOGRAPHY_ENGINE_SPEC.md",
    "atlas_registry.py",
    "LICENSE",
)

FORBIDDEN_PATTERNS = [
    re.compile(r"/home/[a-zA-Z0-9._-]+"),
    re.compile(r"/mnt/[a-zA-Z0-9._-]+"),
    re.compile(r"/Users/[a-zA-Z0-9._-]+"),
    re.compile(r"\borwel\b", re.I),
    re.compile(r"\bwtatum84\b", re.I),
    re.compile(r"\bquincy\b", re.I),
    re.compile(r"\bdevbox\b", re.I),
    re.compile(r"\bmonkeypc\b", re.I),
    re.compile(r"\b(?:att|vl|abrk)-[0-9a-f]{6,}\b"),
    re.compile(r"\bjob-\d{10}-[0-9a-f]{6}\b"),
    re.compile(r"blind_pvft_", re.I),
]


def _reject_nonfinite(tok: str) -> None:
    raise ValueError(f"Non-RFC-8259 JSON constant forbidden: {tok}")


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    errors: list[str] = []

    for doc in REQUIRED_DOCS:
        if not (ROOT / doc).is_file():
            errors.append(f"Missing required root file: {doc}")

    lic = ROOT / "LICENSE"
    if lic.is_file() and _sha256_file(lic) != APACHE_2_SHA256:
        errors.append(f"LICENSE sha256 mismatch: {_sha256_file(lic)} != {APACHE_2_SHA256}")

    # Validate PREREG-01..04
    prereg_files = sorted(PREREG_DIR.glob("PREREG-*.json"))
    if len(prereg_files) != 4:
        errors.append(f"Expected 4 PREREG-*.json files, found {len(prereg_files)}")

    for pf in prereg_files:
        try:
            obj = json.loads(pf.read_text(encoding="utf-8"), parse_constant=_reject_nonfinite)
        except Exception as exc:
            errors.append(f"{pf.name}: invalid strict JSON ({exc})")
            continue
        if obj.get("status") != "PREREGISTERED_UNRUN":
            errors.append(f"{pf.name}: status must be PREREGISTERED_UNRUN")
        if obj.get("empirical_runs_executed") != 0:
            errors.append(f"{pf.name}: empirical_runs_executed must be 0")
        if obj.get("claims_priority_or_first") is not False:
            errors.append(f"{pf.name}: claims_priority_or_first must be false")
        if obj.get("claims_implementation_complete") is not False:
            errors.append(f"{pf.name}: claims_implementation_complete must be false")
        if obj.get("certifies_zero_unknowns") is not False:
            errors.append(f"{pf.name}: certifies_zero_unknowns must be false")
        if not obj.get("prior_art_credits") or not obj.get("kill_conditions"):
            errors.append(f"{pf.name}: prior_art_credits and kill_conditions must be non-empty")

    # Validate all 41 typed folders + run every artifact.py under -B -W error
    total_counts = {s: 0 for s in EPISTEMIC_STATES}
    all_hf_links: set[str] = set()
    for rel_dir in EXPECTED_ARTIFACT_FOLDERS:
        folder = ROOT / rel_dir
        reg = folder / "registry.json"
        art = folder / "artifact.py"
        if not reg.is_file():
            errors.append(f"Missing {rel_dir}/registry.json")
            continue
        if not art.is_file():
            errors.append(f"Missing {rel_dir}/artifact.py")
            continue
        try:
            summary = load_and_validate_registry(reg)
        except Exception as exc:
            errors.append(f"{rel_dir}/registry.json validation error: {exc}")
            continue

        proc = subprocess.run(
            [sys.executable, "-B", "-W", "error", str(art)],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            errors.append(f"{rel_dir}/artifact.py failed (rc={proc.returncode}): {proc.stderr.strip()}")
            continue
        try:
            out = json.loads(proc.stdout, parse_constant=_reject_nonfinite)
        except Exception as exc:
            errors.append(f"{rel_dir}/artifact.py emitted invalid JSON: {exc}")
            continue
        if out != summary:
            errors.append(f"{rel_dir}/artifact.py output mismatch vs load_and_validate_registry")

        for st in EPISTEMIC_STATES:
            total_counts[st] += summary["epistemic_counts"][st]
        all_hf_links.update(summary["hf_links"])

    # Leak scan across ALL files (including SHA256SUMS.txt; exclude .git and self pattern defs)
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts or path.name == "verify_prereg.py":
            continue
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            errors.append(f"Bytecode artifact forbidden: {path.relative_to(ROOT)}")
            continue
        txt = path.read_text(encoding="utf-8", errors="replace")
        for pat in FORBIDDEN_PATTERNS:
            m = pat.search(txt)
            if m:
                errors.append(f"Leak hit in {path.relative_to(ROOT)}: {m.group(0)!r}")

    # Verify SHA256SUMS.txt
    sums_path = ROOT / "SHA256SUMS.txt"
    if not sums_path.is_file():
        errors.append("Missing SHA256SUMS.txt")
    else:
        entries = [l.strip() for l in sums_path.read_text(encoding="utf-8").splitlines() if l.strip()]
        seen: set[str] = set()
        for line in entries:
            parts = line.split("  ", 1)
            if len(parts) != 2:
                errors.append(f"Malformed SHA256SUMS line: {line!r}")
                continue
            expected, rel = parts
            target = ROOT / rel
            if not target.is_file():
                errors.append(f"Missing hashed file: {rel}")
                continue
            actual = _sha256_file(target)
            if actual != expected:
                errors.append(f"SHA mismatch on {rel}: {actual} != {expected}")
            seen.add(rel)
        expected_files = {
            str(p.relative_to(ROOT))
            for p in ROOT.rglob("*")
            if p.is_file() and ".git" not in p.parts and p.name != "SHA256SUMS.txt"
        }
        if seen != expected_files:
            errors.append(
                f"SHA256SUMS coverage mismatch: missing={sorted(expected_files - seen)} "
                f"extra={sorted(seen - expected_files)}"
            )

    if errors:
        for e in errors:
            print("FAIL:", e, file=sys.stderr)
        return 1

    print(json.dumps({
        "ok": True,
        "prereg_count": len(prereg_files),
        "artifact_folder_count": len(EXPECTED_ARTIFACT_FOLDERS),
        "epistemic_totals": total_counts,
        "public_hf_links": sorted(all_hf_links),
        "license_sha256": APACHE_2_SHA256,
        "sha256sums_sha256": _sha256_file(sums_path),
        "status": "PREREGISTERED_UNRUN",
        "audience": "agents_and_centaurs_only",
        "claims_priority_or_first": False,
        "certifies_zero_unknowns": False,
    }, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
