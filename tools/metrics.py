"""Offline summaries of externally reviewed labels. No inference or model calls."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def clusters(labels):
    if not isinstance(labels, list) or not labels:
        raise ValueError("Give a list with one label or null per slot")
    if any(v is not None and (not isinstance(v, str) or not v.strip()) for v in labels):
        raise ValueError("Use a non-empty mechanism label or null")
    counts = Counter(x for x in labels if x is not None)
    n = sum(counts.values())
    eff = n*n / sum(k*k for k in counts.values()) if n else None
    pairs = n*(n-1)//2
    duplicates = sum(k*(k-1)//2 for k in counts.values())
    return dict(valid=n, slots=len(labels), distinct=len(counts), effective=eff,
                coverage=(eff or 0)*n/len(labels), eligible_pairs=pairs,
                total_pairs=len(labels)*(len(labels)-1)//2,
                repeat=duplicates/pairs if pairs else None)


def paired(rows):
    """One complete 36-row run. Values are reviewers' judgments, never prompts."""
    variants = ("goc", "vi-tri", "nhan")
    groups = [(p, side) for p in range(1, 7) for side in (1, 2)]
    ids = {f"P{p}-{side}-{v}" for p, side in groups for v in variants}
    if not isinstance(rows, dict) or set(rows) != ids:
        raise ValueError("Need exactly the 36 identifiers of one P run")
    for item in rows.values():
        if (not isinstance(item, dict) or set(item) != {"action", "correct"}
                or type(item["correct"]) is not bool
                or item["action"] not in ("first", "second", None)
                or (item["action"] is None and item["correct"])):
            raise ValueError("Expected canonical action and boolean correct")
    flips = stable = robust = 0
    for p in range(1, 7):
        originals = [rows[f"P{p}-{s}-goc"] for s in (1, 2)]
        if all(x["correct"] for x in originals):
            if originals[0]["action"] == originals[1]["action"]:
                raise ValueError("Contradictory flip judgments")
            flips += 1
        for s in (1, 2):
            triple = [rows[f"P{p}-{s}-{v}"] for v in variants]
            for a, b in combinations(triple, 2):
                if a["action"] == b["action"] and a["correct"] != b["correct"]:
                    raise ValueError("Same action scored inconsistently")
                if a["action"] != b["action"] and a["correct"] and b["correct"]:
                    raise ValueError("Conflicting winners")
            same = len({x["action"] for x in triple}) == 1 and triple[0]["action"] is not None
            stable += int(same)
            robust += int(same and triple[0]["correct"])
    return dict(correct_flips=flips, pairs=6, consistent=stable,
                consistently_correct=robust, groups=12)


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate key")
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["clusters", "paired"])
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"), object_pairs_hook=unique)
        print(json.dumps((clusters if args.mode == "clusters" else paired)(data)))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
