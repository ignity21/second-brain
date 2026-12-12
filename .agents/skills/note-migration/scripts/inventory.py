#!/usr/bin/env python3
"""Inventory ~/repos/notes source files for a migration batch.

For each source .org file, print: line count, level-1/2 heading outline (with
line numbers and section sizes), image references (resolved, with existence),
file links to other notes, and roamnotes-v2 notes whose title/aliases overlap
the headings. Read-only.

Usage: inventory.py [--src ~/repos/notes] [--depth 2] FILE_OR_DIR...
Paths are relative to <src>/org unless absolute.
"""

from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
V2 = REPO / "roamnotes-v2"

HEADING = re.compile(r"^(\*+)\s+(.*?)\s*(:[\w@:]+:)?\s*$")
IMG_EXT = r"(?:png|jpe?g|gif|svg|webp)"
IMG_LINK = re.compile(r"\[\[(?:file:)?([^]\[]+?\." + IMG_EXT + r")\]")
ORG_LINK = re.compile(r"\[\[file:([^]\[]+?\.org)(?:::[^]\[]*)?\](?:\[([^]\[]*)\])?\]")
WORD = re.compile(r"[a-z][a-z0-9+#]{2,}")
CJK = re.compile(r"[一-鿿]{2,}")
_STOP_WORDS = (
    "the and for with from into what how why are not use using about your this "
    "that notes note part chapter basic basics intro introduction overview misc "
    "other others more advanced common general concepts concept "
    # domain words shared by a whole category; they would match everything
    "c++ python linux"
)
STOP = set(_STOP_WORDS.split())


def words(text: str) -> set[str]:
    return {w for w in WORD.findall(text.lower()) if w not in STOP}


def load_v2() -> list[dict]:
    notes = []
    for f in V2.rglob("*.org"):
        if "LearningPath" in f.parts:
            continue
        title, aliases = "", []
        with f.open(encoding="utf-8", errors="replace") as fh:
            for i, line in enumerate(fh):
                if i > 30:
                    break
                if m := re.match(r"#\+title:\s*(.*)", line, re.IGNORECASE):
                    title = m.group(1).strip()
                elif m := re.match(r"\s*:ROAM_ALIASES:\s*(.*)", line):
                    aliases = re.findall(r'"([^"]+)"|(\S+)', m.group(1))
                    aliases = [a or b for a, b in aliases]
        if title:
            notes.append(
                {
                    "path": f.relative_to(V2),
                    "title": title,
                    "aliases": aliases,
                    "words": words(title + " " + " ".join(aliases)),
                    "bigrams": bigrams(" ".join(aliases)),
                    # all title tokens, so "T-Distribution" is not just "distribution"
                    "ntokens": len(
                        {
                            t
                            for t in re.findall(r"[a-z0-9+#]+", title.lower())
                            if t not in STOP
                        }
                    ),
                }
            )
    return notes


def bigrams(text: str) -> set[str]:
    return {run[i : i + 2] for run in CJK.findall(text) for i in range(len(run) - 1)}


def heading_matches(heading: str, note: dict) -> list[str]:
    """Shared English words or CJK bigrams if `heading` looks like `note`."""
    hw = words(heading)
    common = sorted(note["words"] & hw)
    if common and len(common) / max(note["ntokens"], len(note["words"])) >= 0.6:
        return common
    hb = bigrams(heading)
    cjk = sorted(note["bigrams"] & hb)
    if len(cjk) >= 2 or (cjk and len(hb) == 1):
        return cjk
    return []


def overlaps(headings: list[str], v2: list[dict], limit: int = 15) -> list[tuple]:
    """v2 notes ranked by how many source headings resemble their title/aliases."""
    found = []
    for n in v2:
        hits = [(h, m) for h in headings if (m := heading_matches(h, n))]
        if hits:
            found.append((len(hits), n, hits))
    found.sort(key=lambda t: (-t[0], str(t[1]["path"])))
    return found[:limit]


def inventory(path: Path, org_root: Path, depth: int, v2: list[dict]) -> None:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    rel = path.relative_to(org_root) if path.is_relative_to(org_root) else path
    print(f"\n{'=' * 72}\n{rel}  ({len(lines)} lines)")

    heads = []  # (lineno, level, title)
    for i, line in enumerate(lines, 1):
        if m := HEADING.match(line):
            heads.append((i, len(m.group(1)), m.group(2)))

    print("\n## Outline (line, size)")
    for idx, (ln, lvl, title) in enumerate(heads):
        if lvl > depth:
            continue
        end = next((h[0] for h in heads[idx + 1 :] if h[1] <= lvl), len(lines) + 1)
        print(f"{'  ' * (lvl - 1)}- {title}  [L{ln}, {end - ln}]")

    imgs, links = [], defaultdict(list)
    for i, line in enumerate(lines, 1):
        for m in IMG_LINK.finditer(line):
            target = m.group(1)
            if target.startswith(("http://", "https://")):
                imgs.append((i, target, "remote"))
                continue
            resolved = (path.parent / target).resolve()
            imgs.append((i, str(resolved), "ok" if resolved.exists() else "MISSING"))
        for m in ORG_LINK.finditer(line):
            links[m.group(1)].append(i)

    if imgs:
        print(f"\n## Images ({len(imgs)})")
        for ln, t, st in imgs:
            print(f"  L{ln}  {st:7}  {t}")
    if links:
        print(f"\n## File links to notes ({sum(map(len, links.values()))})")
        for t, lns in sorted(links.items()):
            print(f"  {t}  (L{', L'.join(map(str, lns))})")

    titles = [re.sub(r"^(TODO|DONE)\s+", "", h[2]) for h in heads if h[1] <= depth]
    hits = overlaps(titles, v2)
    if hits:
        print("\n## Possible v2 overlap (headings resembling a v2 title/alias)")
        for count, n, matched in hits:
            print(f"  {n['path']}  — {n['title']}  ({count})")
            for h, m in matched[:4]:
                print(f"      {h}  [{', '.join(m)}]")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--src", default=str(Path.home() / "repos/notes"))
    ap.add_argument("--depth", type=int, default=2)
    ap.add_argument("paths", nargs="+")
    args = ap.parse_args()

    org_root = Path(args.src).expanduser() / "org"
    files: list[Path] = []
    for p in args.paths:
        p = Path(p).expanduser()
        p = p if p.is_absolute() else org_root / p
        files.extend(sorted(p.rglob("*.org")) if p.is_dir() else [p])

    v2 = load_v2()
    for f in files:
        inventory(f, org_root, args.depth, v2)


if __name__ == "__main__":
    main()
