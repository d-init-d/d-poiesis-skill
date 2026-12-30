"""Stage the standalone skill in an explicit workspace. No network or global mode."""
import argparse
from pathlib import Path
import stat

SOURCE = Path(__file__).resolve().parents[1] / "skills" / "d-poiesis"
FILES = ("SKILL.md", "agents/openai.yaml", "references/moves.md",
         "references/voice.md", "references/evidence.md")
TARGETS = {"antigravity": ".agents", "codex": ".agents", "gemini": ".agents",
           "opencode": ".agents", "claude": ".claude", "copilot": ".github"}


def directory_conflict(path, mode):
    kind = "a file" if stat.S_ISREG(mode) else "a non-directory entry"
    return (f"Expected directory at {path}, found {kind}. "
            "Choose another location or back up and rename the blocking entry before retrying.")


def check_path(path):
    for part in (*reversed(path.parents), path):
        try:
            info = part.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & 1024:
            raise ValueError(f"Link or reparse point: {part}")
        if part != path and not stat.S_ISDIR(info.st_mode):
            raise ValueError(directory_conflict(part, info.st_mode))


def payload():
    result = {}
    for name in FILES:
        path = SOURCE / name
        check_path(path)
        if not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Missing or empty source: {name}")
        result[name] = path.read_bytes()
    return result


def install(root, host, apply=False):
    root = Path(root)
    if ".." in root.parts:
        raise ValueError("Use a project path without '..'")
    root = root.absolute()
    check_path(root)
    if not root.is_dir() or root == Path(root.anchor) or root == Path.home():
        raise ValueError("Choose an existing project, not a home or system root")
    target = root / TARGETS[host] / "skills" / SOURCE.name
    check_path(target)
    data = payload()
    if target.exists():
        if not target.is_dir():
            raise FileExistsError(directory_conflict(target, target.lstat().st_mode))
        for name, content in data.items():
            path = target / name
            check_path(path)
            if not path.is_file() or path.read_bytes() != content:
                raise FileExistsError(f"Different or incomplete skill at {target}")
        if {p.relative_to(target).as_posix() for p in target.rglob("*")} != set(FILES) | {"agents", "references"}:
            raise FileExistsError(f"Unexpected entries in {target}")
        return "identical", target
    if not apply:
        return "preview", target
    # Exclusive creation. Roll back only files and empty directories made here.
    made = []
    written = []
    try:
        for directory in (target.parent.parent, target.parent, target,
                          target / "agents", target / "references"):
            if directory in (target.parent.parent, target.parent) and directory.is_dir():
                check_path(directory)
                continue
            directory.mkdir()
            made.append(directory)
        for name, content in data.items():
            path = target / name
            with path.open("xb") as stream:
                written.append(path)
                stream.write(content)
            if path.read_bytes() != content:
                raise OSError(f"Copy mismatch: {name}")
    except BaseException:
        for path in reversed(written):
            path.unlink(missing_ok=True)
        for directory in reversed(made):
            try:
                directory.rmdir()
            except OSError:
                pass
        raise
    return "created", target


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=sorted(TARGETS))
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--apply", action="store_true", help="Create only if absent")
    args = parser.parse_args()
    try:
        print(*install(args.project, args.host, args.apply))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
