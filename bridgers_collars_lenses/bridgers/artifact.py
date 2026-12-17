#!/usr/bin/env python3
"""Executable zero-dependency registry artifact for bridgers_collars_lenses/bridgers.

Audience: agents_and_centaurs_only.
Emits strict RFC-8259 JSON summary of VERIFIED_REPRODUCIBLE, FAILED,
HYPOTHESIZED, and NEEDS_LOCAL_CONTEXT_TRIAL entries + verified HF/GitHub refs.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from atlas_registry import run_folder_artifact

if __name__ == "__main__":
    raise SystemExit(run_folder_artifact(__file__))
