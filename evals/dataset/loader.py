"""Load the eval Q&A dataset, including the human-facing description wrapper."""

from __future__ import annotations

import json
from typing import Any, Dict, List, Tuple


def load_qa_dataset(path: str) -> Tuple[str, List[Dict[str, Any]]]:
    """
    Return (description, pairs).

    Each pair's `ground_truth_bookmark_urls` are existing bookmark pages where
    the answer is expected to come from. The RAGAS judge is separate and does
    not read these URLs as questions.
    """
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    if isinstance(raw, list):
        return "", raw

    if not isinstance(raw, dict) or "pairs" not in raw:
        raise ValueError(
            f"Eval dataset at {path} must be a list of pairs or "
            "{'description': ..., 'pairs': [...]} "
        )

    description = str(raw.get("description", "")).strip()
    pairs = raw["pairs"]
    if not isinstance(pairs, list):
        raise ValueError(f"Eval dataset at {path} has non-list 'pairs'")
    return description, pairs


def load_qa_pairs(path: str) -> List[Dict[str, Any]]:
    """Return only the Q&A pairs used by the eval harness."""
    _, pairs = load_qa_dataset(path)
    return pairs
