"""Build two reproducible archives from an explicit file list into a new directory."""
import argparse
import hashlib
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

if __package__:
    from .install import payload, check_path
else:
    from install import payload, check_path

ROOT = Path(__file__).resolve().parents[1]
EXTRAS = ("README.md", "README.vi.md", "LICENSE",
          "docs/examples.md", "docs/hosts.md", "docs/observations.md",
          "eval/M.txt", "eval/T.txt", "eval/de-bai.jsonl", "eval/README.md",
          "tools/install.py", "tools/prompt.py", "tools/metrics.py", "tools/package.py",
          "tests/test_release.py", "tools/compare.py", "docs/separate-sessions.md")
SKILL_ZIP = "d-poiesis.zip"
SOURCE_ZIP = "d-poiesis-skill-source.zip"


def archive(entries):
    buffer = BytesIO()
    with ZipFile(buffer, "w") as z:
        for name, data in sorted(entries.items()):
            info = ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    with ZipFile(buffer) as z:
        if z.testzip() or set(z.namelist()) != set(entries):
            raise ValueError("Archive mismatch")
    return buffer.getvalue()


def build(output):
    output = Path(output).absolute()
    if ".." in output.parts:
        raise ValueError("Use a fresh output path without '..'")
    check_path(output)
    skill = {"d-poiesis/" + k: v for k, v in payload().items()}
    src = {"skills/" + k: v for k, v in skill.items()}
    for key in EXTRAS:
        check_path(ROOT / key)
        src[key] = (ROOT / key).read_bytes()
    bundles = {SKILL_ZIP: archive(skill),
               SOURCE_ZIP: archive({"d-poiesis-skill/" + k: v for k, v in src.items()})}
    sums = "".join(f"{hashlib.sha256(v).hexdigest()}  {k}\n" for k, v in bundles.items())
    output.mkdir()
    for name, data in {**bundles, "SHA256SUMS": sums.encode("ascii")}.items():
        with (output / name).open("xb") as f:
            f.write(data)
    return sums


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        print(build(args.output), end="")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
