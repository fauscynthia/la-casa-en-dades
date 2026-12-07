#!/usr/bin/env python3
"""Validate the skills and package them as upload-ready zips.

  python3 build.py --check      validate only (what CI runs)
  python3 build.py              validate + write dist/<skill>.zip (public versions), plus a
                                .skill copy of each for claude.ai's "Upload new version" dialog
  python3 build.py --personal   also write dist/personal/<skill>.zip with the files in
                                personal/<skill>/ swapped in; if personal/copy-to.txt names a
                                folder, copy them there too
"""
import argparse
import re
import shutil
import sys
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"
PERSONAL = ROOT / "personal"
DIST = ROOT / "dist"

MAX_DESCRIPTION = 1024  # claude.ai rejects longer descriptions; `claude plugin validate` doesn't catch it
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
# Strings that must never ship in a public zip: guards it against personal data from `personal/`.
PRIVATE_MARKERS = ["Pisos idealista", "collection://", "app.notion.com/p/", "@gmail.com"]


def skill_files(folder: Path) -> list[Path]:
    return sorted(p for p in folder.rglob("*") if p.is_file() and not any(
        part.startswith(".") for part in p.relative_to(folder).parts))


def effective_files(folder: Path, overlays: list[Path] = ()) -> dict[Path, Path]:
    """Relative path → source file, with each overlay folder's files swapped in, in order.
    An overlay may only replace existing files, so a typo can't add a stray file."""
    files = {p.relative_to(folder): p for p in skill_files(folder)}
    for overlay in overlays:
        if not overlay.is_dir():
            continue
        for p in skill_files(overlay):
            rel = p.relative_to(overlay)
            if rel not in files:
                sys.exit(f"overlay {p} has no counterpart in {folder} (typo?)")
            files[rel] = p
    return files


def check_skill(folder: Path, overlays: list[Path] = (), label: str = "") -> list[str]:
    errors = []
    files = effective_files(folder, overlays)
    label = label or folder.name
    skill_md = files.get(Path("SKILL.md"))
    if not skill_md:
        return [f"{label}: no SKILL.md"]
    match = FRONTMATTER_RE.match(skill_md.read_text(encoding="utf-8"))
    if not match:
        return [f"{label}: SKILL.md has no YAML frontmatter"]
    meta = yaml.safe_load(match.group(1)) or {}
    name, description = meta.get("name"), meta.get("description") or ""
    if name != folder.name:
        errors.append(f"{label}: frontmatter name {name!r} must equal the folder name")
    if not NAME_RE.match(folder.name):
        errors.append(f"{folder.name}: folder name must be lowercase-with-hyphens")
    if not description.strip():
        errors.append(f"{label}: empty description")
    if len(description) > MAX_DESCRIPTION:
        errors.append(f"{label}: description is {len(description)} chars (max {MAX_DESCRIPTION})")
    for path in files.values():
        text = path.read_text(encoding="utf-8", errors="ignore")
        for marker in PRIVATE_MARKERS:
            if marker in text:
                errors.append(f"{path.relative_to(ROOT)}: contains private marker {marker!r}")
    profile = files.get(Path("scoring-profile.md"))
    if profile and "profile_status: example" not in profile.read_text(encoding="utf-8"):
        errors.append(f"{label}: shipped scoring-profile.md must be the example profile")
    print(f"  {label}: description {len(description)}/{MAX_DESCRIPTION} chars")
    return errors


def write_zip(folder: Path, out: Path, overlays: list[Path] = ()) -> None:
    """Zip so the archive contains <skill>/... (claude.ai checks the folder name)."""
    files = effective_files(folder, overlays)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel, src in sorted(files.items()):
            zf.write(src, Path(folder.name) / rel)
    print(f"  wrote {out.relative_to(ROOT)}")
    # claude.ai's "Upload new version" dialog takes .skill (same zip, other extension), not .zip.
    skill = out.with_suffix(".skill")
    shutil.copy2(out, skill)
    print(f"  wrote {skill.relative_to(ROOT)}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="validate only")
    parser.add_argument("--personal", action="store_true", help="also build personal zips")
    args = parser.parse_args()

    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    if not folders:
        sys.exit("no skills found")
    print("Checking skills:")
    errors = [e for f in folders for e in check_skill(f)]
    if errors:
        print("\n".join(f"ERROR {e}" for e in errors))
        sys.exit(1)
    if args.check:
        print("OK")
        return

    print("Building:")
    for f in folders:
        write_zip(f, DIST / f"{f.name}.zip")
    if args.personal:
        if not PERSONAL.is_dir():
            sys.exit("--personal needs a personal/ folder (see README → Maintainers)")
        copy_file = PERSONAL / "copy-to.txt"
        copy_to = Path(copy_file.read_text().strip()) if copy_file.is_file() else None
        if copy_to and not copy_to.is_dir():
            sys.exit(f"{copy_file} names {copy_to}, which is not a folder")
        for f in folders:
            out = DIST / "personal" / f"{f.name}.zip"
            write_zip(f, out, [PERSONAL / f.name])
            if copy_to:
                for built in (out, out.with_suffix(".skill")):
                    shutil.copy2(built, copy_to / built.name)
                    print(f"  copied to {copy_to / built.name}")


if __name__ == "__main__":
    main()
