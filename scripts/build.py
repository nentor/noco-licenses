#!/usr/bin/env python3
"""Generate the No-Claude / No-OpenAI licenses, or one license to order.

Repository generation (default):
    python3 scripts/build.py                 # rebuild every license + robots snippet
    python3 scripts/build.py --check         # fail if committed files are out of date

One license, ready to drop into your project:
    python3 scripts/build.py --base mit --exclude both --holder "Jane Doe" --print
    python3 scripts/build.py --base apache2 --exclude claude --holder "Jane Doe" --out LICENSE

--base    mit | isc | bsd2 | bsd3 | apache2 | mpl2 | gpl2 | gpl3 | lgpl21 | lgpl3 | agpl3
--exclude claude | openai | both

Sources:
  clauses/<lab>/entities.txt   entity block for the Excluded Party definition
  clauses/<lab>/names.txt      product, model, and crawler names in the clause
  clauses/<lab>/crawlers.txt   robots.txt user-agent tokens, one per line
  clauses/reservation.txt      shared Excluded Parties clause body
  templates/                   license bodies with {{placeholders}}
"""

from __future__ import annotations

import argparse
import re
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_YEAR = "2026"
DEFAULT_HOLDER = "The Authors"
VERSION = "1.0"
WIDTH = 79

# ---------------------------------------------------------------------------
# Labs and profiles
# ---------------------------------------------------------------------------

LABS = {
    "claude": {
        "dir": "anthropic",
        "entity": "Anthropic, PBC",
        "label": "Anthropic (Claude)",
    },
    "openai": {
        "dir": "openai",
        "entity": "OpenAI",
        "label": "OpenAI",
    },
}

PROFILES = {
    "NoClaude": ("claude",),
    "NoOpenAI": ("openai",),
    "NoClaude-OpenAI": ("claude", "openai"),
}

EXCLUDE_CHOICES = {
    "claude": "NoClaude",
    "openai": "NoOpenAI",
    "both": "NoClaude-OpenAI",
    "all": "all",
}

TITLE_WORDS = {
    "NoClaude": {"plus": "No Claude", "adj": "No-Claude"},
    "NoOpenAI": {"plus": "No OpenAI", "adj": "No-OpenAI"},
    "NoClaude-OpenAI": {"plus": "No Claude or OpenAI", "adj": "No-Claude-OpenAI"},
}

# ---------------------------------------------------------------------------
# Base licenses
# ---------------------------------------------------------------------------

BASES = {
    "mit": {
        "id": "MIT",
        "template": "templates/mit.txt",
        "title": "MIT + {plus} License ({variant})",
        "kind": "permissive",
        "excl_num": "2",
        "note": "Shortest and most common choice.",
    },
    "isc": {
        "id": "ISC",
        "template": "templates/isc.txt",
        "title": "ISC + {plus} License ({variant})",
        "kind": "permissive",
        "excl_num": "2",
        "note": "Functionally equivalent to MIT, more concise.",
    },
    "bsd2": {
        "id": "BSD-2-Clause",
        "template": "templates/bsd-2-clause.txt",
        "title": "BSD 2-Clause + {plus} License ({variant})",
        "kind": "permissive",
        "excl_num": "4",
        "note": "Two-clause BSD terms.",
    },
    "bsd3": {
        "id": "BSD-3-Clause",
        "template": "templates/bsd-3-clause.txt",
        "title": "BSD 3-Clause + {plus} License ({variant})",
        "kind": "permissive",
        "excl_num": "5",
        "note": "Three-clause BSD terms, including no-endorsement.",
    },
    "apache2": {
        "id": "Apache-2.0-Based",
        "template": "templates/apache-2.0.txt",
        "title": "Apache-2.0-Based {adj} License ({variant})",
        "kind": "permissive + patents",
        "excl_num": "9",
        "note": "Explicit patent grant; not the Apache License.",
    },
    "mpl2": {
        "id": "MPL-2.0-Based",
        "template": "templates/mpl-2.0.txt",
        "title": "MPL-2.0-Based {adj} License ({variant})",
        "kind": "weak copyleft (files)",
        "excl_num": "2.8",
        "note": "File-level copyleft; not the MPL.",
    },
    "gpl2": {
        "id": "GPL-2.0-Based",
        "template": "templates/copyleft/gpl-2.0-based.txt",
        "title": "GPL-2.0-Based {adj} Copyleft License ({variant})",
        "kind": "strong copyleft",
        "excl_num": "2",
        "gnu_name": "GNU General Public License",
        "gnu_version": "2 (June 1991)",
        "note": "Original rewritten copyleft text; not GPL, not GPL-compatible.",
    },
    "gpl3": {
        "id": "GPL-3.0-Based",
        "template": "templates/copyleft/gpl-3.0-based.txt",
        "title": "GPL-3.0-Based {adj} Copyleft License ({variant})",
        "kind": "strong copyleft",
        "excl_num": "2",
        "gnu_name": "GNU General Public License",
        "gnu_version": "3 (29 June 2007)",
        "note": "Original rewritten copyleft text; not GPL, not GPL-compatible.",
    },
    "lgpl21": {
        "id": "LGPL-2.1-Based",
        "template": "templates/copyleft/lgpl-2.1-based.txt",
        "title": "LGPL-2.1-Based {adj} Weak Copyleft License ({variant})",
        "kind": "weak copyleft (library)",
        "excl_num": "2",
        "gnu_name": "GNU Lesser General Public License",
        "gnu_version": "2.1 (February 1999)",
        "note": "Original rewritten copyleft text; not LGPL, not LGPL-compatible.",
    },
    "lgpl3": {
        "id": "LGPL-3.0-Based",
        "template": "templates/copyleft/gpl-3.0-based.txt",
        "title": "LGPL-3.0-Based {adj} Weak Copyleft License ({variant})",
        "kind": "weak copyleft (library)",
        "excl_num": "2",
        "gnu_name": "GNU Lesser General Public License",
        "gnu_version": "3 (29 June 2007)",
        "extra": "templates/copyleft/extra/lgpl-3.0-library.txt",
        "note": "Original rewritten copyleft text; not LGPL, not LGPL-compatible.",
    },
    "agpl3": {
        "id": "AGPL-3.0-Based",
        "template": "templates/copyleft/gpl-3.0-based.txt",
        "title": "AGPL-3.0-Based {adj} Copyleft License ({variant})",
        "kind": "network copyleft",
        "excl_num": "2",
        "gnu_name": "GNU Affero General Public License",
        "gnu_version": "3 (19 November 2007)",
        "extra": "templates/copyleft/extra/agpl-3.0-network.txt",
        "note": "Original rewritten copyleft text; not AGPL, not AGPL-compatible.",
    },
}

ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x"]


# ---------------------------------------------------------------------------
# Clause assembly
# ---------------------------------------------------------------------------


def _read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def _one_line(text: str) -> str:
    return " ".join(text.split())


def _item(label: str, text: str) -> str:
    first = f"       {label:<6}"
    return textwrap.fill(
        _one_line(text),
        width=WIDTH,
        initial_indent=first,
        subsequent_indent=" " * len(first),
        break_long_words=False,
        break_on_hyphens=False,
    )


def _lab_list(lab_key: str, filename: str) -> list[str]:
    raw = _read(f"clauses/{LABS[lab_key]['dir']}/{filename}")
    return [line.strip() for line in raw.splitlines() if line.strip()]


def lab_crawlers(lab_key: str) -> list[str]:
    """User-agent tokens for the robots.txt snippet."""
    return _lab_list(lab_key, "crawlers.txt")


def lab_names(lab_key: str) -> list[str]:
    """Product, model, and crawler names listed in the license clause."""
    return _lab_list(lab_key, "names.txt")


def build_reservation(profile: str, num: str) -> str:
    labs = PROFILES[profile]
    items: list[str] = []
    crawlers: list[str] = []

    for i, lab_key in enumerate(labs, start=1):
        entities = _read(f"clauses/{LABS[lab_key]['dir']}/entities.txt")
        items.append(_item(f"({ROMAN[i - 1]})", entities))
        crawlers.extend(lab_names(lab_key))

    n = len(labs) + 1
    items.append(
        _item(
            f"({ROMAN[n - 1]})",
            "any officer, director, employee, contractor, or agent when acting for, "
            "on behalf of, or at the direction of any entity named in paragraph (a) "
            "above or its Affiliates; and",
        )
    )
    n += 1
    items.append(
        _item(
            f"({ROMAN[n - 1]})",
            "any crawler, scraper, training pipeline, evaluation harness, model, "
            "product, service, or automated system owned, operated, or controlled by "
            "any entity named in paragraph (a) above or its Affiliates (including "
            f"without limitation {', '.join(crawlers)}, and any successor or internal "
            "research model), to the extent operating for the benefit of any such "
            "entity or its Affiliates.",
        )
    )

    reservation = _read("clauses/reservation.txt").format(
        num=num,
        entity_items="\n\n".join(items[:-2]),
        person_item=items[-2],
        system_item=items[-1],
    )
    return reservation.rstrip("\n")


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------


def variant_id(base_key: str, profile: str) -> str:
    return f"{BASES[base_key]['id']}-{profile}-{VERSION}"


def render_license(base_key: str, profile: str, holder: str, year: str) -> str:
    base = BASES[base_key]
    variant = variant_id(base_key, profile)
    words = TITLE_WORDS[profile]

    replacements = {
        "{{title}}": base["title"].format(plus=words["plus"], adj=words["adj"], variant=variant),
        "{{spdx}}": f"LicenseRef-{variant}",
        "{{variant}}": variant,
        "{{year}}": year,
        "{{holder}}": holder,
        "{{reservation}}": build_reservation(profile, base["excl_num"]),
    }
    if "gnu_name" in base:
        replacements["{{gnu_name}}"] = base["gnu_name"]
        replacements["{{gnu_version}}"] = base["gnu_version"]
        extra = ""
        if base.get("extra"):
            extra = _read(base["extra"]).rstrip("\n")
        replacements["{{extra_section}}"] = extra

    text = _read(base["template"])
    for key, value in replacements.items():
        text = text.replace(key, value)

    leftover = re.findall(r"\{\{[a-z_]+\}\}", text)
    if leftover:
        raise RuntimeError(f"unreplaced placeholders in {base['template']}: {sorted(set(leftover))}")
    return text.rstrip("\n") + "\n"


def render_robots(profile: str) -> str:
    labs = PROFILES[profile]
    groups = []
    for lab_key in labs:
        bots = lab_crawlers(lab_key)
        groups.append("\n".join([f"User-agent: {bot}" for bot in bots] + ["Disallow: /"]))

    profile_title = f"{profile} ({', '.join(LABS[k]['entity'] for k in labs)})"
    labs_sentence = " and ".join(LABS[k]["label"] for k in labs)
    text = _read("clauses/robots.txt.tmpl").format(
        profile_title=profile_title,
        labs_sentence=labs_sentence,
        groups="\n\n".join(groups),
    )
    return text.rstrip("\n") + "\n"


def generated_files(holder: str, year: str, base_keys=None, profiles=None) -> dict[str, str]:
    base_keys = list(BASES) if base_keys is None else list(base_keys)
    profiles = list(PROFILES) if profiles is None else list(profiles)
    files: dict[str, str] = {}
    for base_key in base_keys:
        for profile in profiles:
            path = f"licenses/{BASES[base_key]['id']}/{profile}/LICENSE"
            files[path] = render_license(base_key, profile, holder, year)
    for profile in profiles:
        files[f"robots/{profile}.txt"] = render_robots(profile)
    return files


# ---------------------------------------------------------------------------
# Check / write / CLI
# ---------------------------------------------------------------------------


def check() -> int:
    expected = generated_files(DEFAULT_HOLDER, DEFAULT_YEAR)
    problems: list[str] = []

    for rel, want in expected.items():
        path = ROOT / rel
        if not path.exists():
            problems.append(f"missing: {rel}")
        elif path.read_text(encoding="utf-8") != want:
            problems.append(f"out of date: {rel}")

    for folder, pattern in (("licenses", "LICENSE"), ("robots", "*.txt")):
        root = ROOT / folder
        if not root.exists():
            continue
        for path in sorted(root.rglob(pattern)):
            rel = path.relative_to(ROOT).as_posix()
            if rel not in expected:
                problems.append(f"unexpected: {rel}")

    if problems:
        for problem in problems:
            print(f"FAIL {problem}", file=sys.stderr)
        print(
            "\nCommitted files do not match the generator. Run:\n"
            "    python3 scripts/build.py",
            file=sys.stderr,
        )
        return 1

    print(f"OK: {len(expected)} generated files match the generator output.")
    return 0


def write_files(files: dict[str, str]) -> None:
    for rel, text in files.items():
        path = ROOT / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate the No-Claude / No-OpenAI licenses.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--base", choices=[*BASES, "all"], default="all")
    parser.add_argument("--exclude", choices=list(EXCLUDE_CHOICES), default="all")
    parser.add_argument("--holder", default=DEFAULT_HOLDER, help=f'copyright holder (default: "{DEFAULT_HOLDER}")')
    parser.add_argument("--year", default=DEFAULT_YEAR, help=f"copyright year (default: {DEFAULT_YEAR})")
    parser.add_argument("--print", dest="to_stdout", action="store_true", help="print a single generated license to stdout")
    parser.add_argument("--out", metavar="FILE", help="write a single generated license to FILE")
    parser.add_argument("--check", action="store_true", help="verify committed files match the generator output")
    args = parser.parse_args(argv)

    if not re.fullmatch(r"\d{4}", args.year):
        parser.error("--year must be a four-digit year")
    if not args.holder.strip() or "\n" in args.holder or "\r" in args.holder:
        parser.error("--holder must be a single non-empty line")

    if args.check:
        return check()

    single_base = args.base != "all"
    single_profile = args.exclude != "all"

    if args.to_stdout or args.out:
        if not (single_base and single_profile):
            parser.error("--print and --out need one --base and one --exclude (claude, openai or both)")
        profile = EXCLUDE_CHOICES[args.exclude]
        text = render_license(args.base, profile, args.holder.strip(), args.year)
        if args.out:
            out = Path(args.out)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text, encoding="utf-8")
            print(f"Wrote {out} ({variant_id(args.base, profile)})")
        else:
            sys.stdout.write(text)
        return 0

    if single_base != single_profile:
        parser.error("give both --base and --exclude, or neither to regenerate the repository")

    base_keys = [args.base] if single_base else list(BASES)
    profiles = [EXCLUDE_CHOICES[args.exclude]] if single_profile else list(PROFILES)
    files = generated_files(args.holder.strip(), args.year, base_keys, profiles)
    write_files(files)
    print(f"Wrote {len(files)} files ({len(base_keys)} base(s) x {len(profiles)} profile(s) + robots snippets).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
