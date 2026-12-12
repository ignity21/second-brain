#!/usr/bin/env python3
"""Apply the CC note types' fields, templates and styling to Anki.

The source of truth is ankinotes/note-types/: style.css plus one HTML file
per card side. This script, via AnkiConnect (Anki must be running):

1. saves the current fields, templates and styling of each model to
   ankinotes/note-types/backup/<model>.json (first run only, so the
   pre-change state is kept);
2. adds missing fields (e.g. the optional Source field) at the end;
3. replaces the card templates, keeping Anki's card names;
4. replaces the styling.

Usage:
    python3 scripts/anki_note_types.py --dry-run   # show what would change
    python3 scripts/anki_note_types.py             # apply
    python3 scripts/anki_note_types.py --preview out.html
        # render sample cards in light and dark mode, without Anki
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TYPES_DIR = ROOT / "ankinotes" / "note-types"
BACKUP_DIR = TYPES_DIR / "backup"
ANKI_CONNECT = "http://127.0.0.1:8765"


@dataclass(frozen=True)
class Model:
    name: str
    fields: tuple[str, ...]
    # (front file, back file) per card, in Anki's card order
    cards: tuple[tuple[str, str], ...]


MODELS = (
    Model("CC Basic", ("Front", "Back", "Source"), (("basic-front", "basic-back"),)),
    Model(
        "CC Basic (R)",
        ("Front", "Back", "Source"),
        (("basic-front", "basic-back"), ("basic-reverse-front", "basic-reverse-back")),
    ),
    Model("CC Cloze", ("Text", "Back", "Source"), (("cloze-front", "cloze-back"),)),
)


def invoke(action: str, **params: object) -> object:
    body = json.dumps({"action": action, "version": 6, "params": params}).encode()
    request = urllib.request.Request(ANKI_CONNECT, body)
    with urllib.request.urlopen(request, timeout=10) as response:
        reply = json.load(response)
    if reply["error"] is not None:
        raise RuntimeError(f"{action}: {reply['error']}")
    return reply["result"]


def read(name: str) -> str:
    return (TYPES_DIR / name).read_text(encoding="utf-8")


def backup(model: Model) -> None:
    path = BACKUP_DIR / f"{model.name}.json"
    if path.exists():
        return
    BACKUP_DIR.mkdir(exist_ok=True)
    state = {
        "fields": invoke("modelFieldNames", modelName=model.name),
        "templates": invoke("modelTemplates", modelName=model.name),
        "styling": invoke("modelStyling", modelName=model.name)["css"],
    }
    path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"  backed up to {path.relative_to(ROOT)}")


def apply(model: Model, dry_run: bool) -> None:
    print(model.name)
    fields: list[str] = invoke("modelFieldNames", modelName=model.name)  # type: ignore[assignment]
    unknown = [f for f in fields if f not in model.fields]
    if unknown:
        sys.exit(f"  unexpected fields {unknown}; update MODELS first")
    missing = [f for f in model.fields if f not in fields]

    templates: dict[str, dict[str, str]] = invoke("modelTemplates", modelName=model.name)  # type: ignore[assignment]
    names = list(templates)
    if len(names) != len(model.cards):
        sys.exit(f"  Anki has cards {names}, expected {len(model.cards)}")

    print(f"  fields to add: {missing or 'none'}")
    print(f"  templates: {', '.join(names)}; styling: style.css")
    if dry_run:
        return

    backup(model)
    for field in missing:
        invoke("modelFieldAdd", modelName=model.name, fieldName=field, index=len(fields))
        fields.append(field)
    invoke(
        "updateModelTemplates",
        model={
            "name": model.name,
            "templates": {
                name: {"Front": read(f"{front}.html"), "Back": read(f"{back}.html")}
                for name, (front, back) in zip(names, model.cards)
            },
        },
    )
    invoke("updateModelStyling", model={"name": model.name, "css": read("style.css")})
    print("  applied")


# --- preview -----------------------------------------------------------------

SAMPLES = {
    "CC Basic": {
        "Front": "<p>Why does <code>sudo echo x &gt; /etc/foo.conf</code> fail?</p>",
        "Back": (
            "<p>Your unprivileged shell performs the redirection before <code>sudo</code> runs. "
            "Use <b>tee</b>:</p>\n<div class=\"org-src-container\"><pre class=\"src src-sh\"><code>"
            "echo x | sudo tee /etc/foo.conf &gt;/dev/null</code></pre></div>\n"
            "<table><thead><tr><th>Option</th><th>Effect</th></tr></thead>"
            "<tbody><tr><td><code>-a</code></td><td>append</td></tr></tbody></table>"
        ),
        "Source": "<p>Linux Users, Groups and Credentials</p>",
    },
    "CC Cloze": {
        "Text": "<p>Load average counts tasks in state {{c1::R and D}}, as a decaying average with \\(\\tau\\) = 1, 5, 15 min.</p>",
        "Back": "",
        "Source": "",
    },
}


def render(template: str, fields: dict[str, str], side_front: str = "", reveal: bool = True) -> str:
    def section(match: re.Match[str]) -> str:
        return match.group(2) if fields.get(match.group(1)) else ""

    html = re.sub(r"\{\{#(\w+)\}\}(.*?)\{\{/\1\}\}", section, template, flags=re.S)

    def cloze(match: re.Match[str]) -> str:
        text = fields[match.group(1)]
        if reveal:
            return re.sub(r"\{\{c\d+::(.*?)(::.*?)?\}\}", r'<span class="cloze">\1</span>', text)
        return re.sub(r"\{\{c\d+::(.*?)(::.*?)?\}\}", '<span class="cloze">[...]</span>', text)

    html = re.sub(r"\{\{cloze:(\w+)\}\}", cloze, html)
    html = html.replace("{{FrontSide}}", side_front).replace("{{Subdeck}}", "Linux")
    return re.sub(r"\{\{(\w+)\}\}", lambda m: fields.get(m.group(1), ""), html)


def preview(out: Path) -> None:
    css = read("style.css")
    cells = []
    for night in (False, True):
        for model_name, front_file, back_file in (
            ("CC Basic", "basic-front", "basic-back"),
            ("CC Cloze", "cloze-front", "cloze-back"),
        ):
            fields = SAMPLES[model_name]
            front = render(read(f"{front_file}.html"), fields, reveal=False)
            back = render(read(f"{back_file}.html"), fields, side_front=front)
            mode = " nightMode" if night else ""
            for side in (front, back):
                cells.append(f'<div class="card{mode}">{side}</div>')
    grid = "\n".join(f'<div class="cell">{c}</div>' for c in cells)
    out.write_text(
        "<!DOCTYPE html><html><head><meta charset='utf-8'><style>"
        f"{css}\n.grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}}"
        ".cell .card{min-height:0}</style>"
        '<script src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js"></script>'
        f"</head><body style='margin:0'><div class='grid'>{grid}</div></body></html>",
        encoding="utf-8",
    )
    print(f"wrote {out}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--preview", type=Path, metavar="HTML")
    args = parser.parse_args()
    if args.preview:
        preview(args.preview)
        return
    try:
        invoke("version")
    except OSError:
        sys.exit("AnkiConnect is not reachable; open Anki first")
    for model in MODELS:
        apply(model, args.dry_run)


if __name__ == "__main__":
    main()
