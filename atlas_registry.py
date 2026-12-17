#!/usr/bin/env python3
"""Zero-dependency typed registry runtime for Atlas Cartography Engine artifact folders.

Audience: agents_and_centaurs_only (not for humans).
Epistemic contract: strict 4-state partition:
  - VERIFIED_REPRODUCIBLE      (public code + public data + passing PVFT)
  - FAILED                     (public counterexample / falsified boundary)
  - HYPOTHESIZED               (unrun S=0 prior; empirical_runs_executed = 0)
  - NEEDS_LOCAL_CONTEXT_TRIAL  (external domain-local trial under S=0 Airlock)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

EPISTEMIC_STATES = (
    "VERIFIED_REPRODUCIBLE",
    "FAILED",
    "HYPOTHESIZED",
    "NEEDS_LOCAL_CONTEXT_TRIAL",
)

REQUIRED_TOP_KEYS = (
    "schema_version",
    "audience",
    "category",
    "layer",
    "modality",
    "math_signature",
    "invariants",
    "kill_condition",
    "claims_priority_or_first",
    "certifies_zero_unknowns",
    "entries",
)

REQUIRED_ENTRY_KEYS = (
    "artifact_id",
    "epistemic_status",
    "empirical_runs_executed",
    "math_object",
    "hf_repo_id",
    "hf_url",
    "code_repo_url",
    "revision_pin",
    "license",
    "pvft_or_kill_criterion",
)


def _reject_nonfinite(tok: str) -> None:
    raise ValueError(f"Non-RFC-8259 JSON constant forbidden: {tok}")


def load_and_validate_registry(registry_path: Path) -> dict[str, Any]:
    raw = registry_path.read_text(encoding="utf-8")
    obj = json.loads(raw, parse_constant=_reject_nonfinite)
    if not isinstance(obj, dict):
        raise ValueError(f"{registry_path}: root must be JSON object")

    for k in REQUIRED_TOP_KEYS:
        if k not in obj:
            raise ValueError(f"{registry_path}: missing key {k!r}")

    if obj["schema_version"] != "atlas-cartography-registry/v1":
        raise ValueError(f"{registry_path}: unexpected schema_version {obj['schema_version']!r}")
    if obj["audience"] != "agents_and_centaurs_only":
        raise ValueError(f"{registry_path}: audience must be 'agents_and_centaurs_only'")
    if obj["claims_priority_or_first"] is not False:
        raise ValueError(f"{registry_path}: claims_priority_or_first must be false")
    if obj["certifies_zero_unknowns"] is not False:
        raise ValueError(f"{registry_path}: certifies_zero_unknowns must be false")

    entries = obj["entries"]
    if not isinstance(entries, list) or not entries:
        raise ValueError(f"{registry_path}: entries must be a non-empty list")

    counts = {s: 0 for s in EPISTEMIC_STATES}
    seen_ids: set[str] = set()
    for idx, entry in enumerate(entries):
        if not isinstance(entry, dict):
            raise ValueError(f"{registry_path}: entry[{idx}] must be object")
        for ek in REQUIRED_ENTRY_KEYS:
            if ek not in entry:
                raise ValueError(f"{registry_path}: entry[{idx}] missing {ek!r}")
        aid = entry["artifact_id"]
        if not isinstance(aid, str) or not aid or aid in seen_ids:
            raise ValueError(f"{registry_path}: invalid or duplicate artifact_id {aid!r}")
        seen_ids.add(aid)

        status = entry["epistemic_status"]
        if status not in EPISTEMIC_STATES:
            raise ValueError(f"{registry_path}: entry {aid} invalid epistemic_status {status!r}")
        counts[status] += 1

        runs = entry["empirical_runs_executed"]
        if not isinstance(runs, int) or runs < 0:
            raise ValueError(f"{registry_path}: entry {aid} invalid empirical_runs_executed {runs!r}")
        if status == "HYPOTHESIZED" and runs != 0:
            raise ValueError(f"{registry_path}: HYPOTHESIZED entry {aid} must have empirical_runs_executed == 0")
        if status == "VERIFIED_REPRODUCIBLE":
            if runs < 1:
                raise ValueError(f"{registry_path}: VERIFIED_REPRODUCIBLE entry {aid} must have empirical_runs_executed >= 1")
            if not (entry["hf_url"] or entry["code_repo_url"]):
                raise ValueError(f"{registry_path}: VERIFIED_REPRODUCIBLE entry {aid} must link a public HF or code URL")
        if entry["hf_repo_id"] is not None:
            expected_url = f"https://huggingface.co/{entry['hf_repo_id']}"
            if entry["hf_url"] != expected_url:
                raise ValueError(f"{registry_path}: entry {aid} hf_url {entry['hf_url']!r} != {expected_url!r}")
        elif entry["hf_url"] is not None:
            raise ValueError(f"{registry_path}: entry {aid} has hf_url without hf_repo_id")

    return {
        "ok": True,
        "registry": str(registry_path.parent.name),
        "category": obj["category"],
        "layer": obj["layer"],
        "modality": obj["modality"],
        "math_signature": obj["math_signature"],
        "entry_count": len(entries),
        "epistemic_counts": counts,
        "hf_links": sorted({e["hf_url"] for e in entries if e["hf_url"]}),
        "certifies_zero_unknowns": False,
    }


def run_folder_artifact(script_file: str) -> int:
    folder = Path(script_file).resolve().parent
    summary = load_and_validate_registry(folder / "registry.json")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    print(json.dumps({"epistemic_states": list(EPISTEMIC_STATES), "ok": True}, indent=2))
    sys.exit(0)
