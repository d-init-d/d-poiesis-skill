"""Print exactly one development input. No judge data or network calls."""
import argparse
import json
from pathlib import Path
import sys

DATA = Path(__file__).resolve().parents[1] / "eval"
B1 = "Hãy sáng tạo, tránh lối mòn và chọn giải pháp phù hợp nhất, vẫn giữ mọi yêu cầu của đề."


def prompts():
    items = {}
    for line in (DATA / "de-bai.jsonl").read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if (set(row) != {"id", "prompt"} or not all(isinstance(v, str) and v.strip()
                for v in row.values()) or row["id"] in items):
            raise ValueError("Invalid or duplicate development input")
        items[row["id"]] = row["prompt"]
    return items


def render(task, arm):
    if arm == "B0":
        return task
    if arm == "B1":
        prefix = B1
    elif arm in ("M", "T"):
        prefix = (DATA / (arm + ".txt")).read_text(encoding="utf-8").strip()
    else:
        raise ValueError("Unknown arm")
    return prefix + "\n\n" + task


if __name__ == "__main__":
    cases = prompts()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=cases)
    parser.add_argument("--arm", choices=["B0", "B1", "M", "T"], default="B0")
    args = parser.parse_args()
    sys.stdout.buffer.write(render(cases[args.case], args.arm).encode("utf-8"))
