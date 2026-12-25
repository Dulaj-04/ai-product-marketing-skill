"""Rebuild the generated files: graded lessons, playbooks, strategy index and the skill zips.

Run from anywhere: python3 tools/build.py
"""
import re
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "ai-product-marketing"
REFS = SKILL / "references"
VIDEOS = ROOT / "research" / "ad-videos"
LOCAL_SKILL = ROOT / "sri-lanka-product-films"

STRATEGY_FILES = [
    "strategies-14-to-136", "strategies-137-to-228", "audience-feedback", "concept-and-continuity", "material-events",
    "product-rules-and-ranges",
]
PLAYBOOK_FILES = [
    "production-methods", "concept-and-continuity", "modes", "spec-ad-workflow",
    "senior-direction", "material-events", "product-rules-and-ranges", "camera-and-motion",
    "prompt-formulas", "long-films",
    "negative-prompts-and-qa", "finishing-and-testing", "audience-feedback", "social-versions",
    "strategies-14-to-136", "strategies-137-to-228",
]
LOCAL_FILES = [
    "product-plans", "premium-look", "prompts-and-examples", "ideas", "brands-and-buyers",
    "seasons-and-rituals", "objects-food-crafts", "respect-and-offence", "rules-and-marks", "language-and-type",
]
CATEGORIES = {
    "FOOD": "Food", "BEV": "Drinks", "BEAU": "Beauty and spa", "FRAG": "Fragrance",
    "JEWL": "Watches and jewellery", "FASH": "Clothes, shoes and bags",
    "SHOE": "Clothes, shoes and bags", "TECH": "Technology", "APP": "Apps and services",
    "AUTO": "Cars and bikes", "HOME": "Home", "UGC": "Creator style",
}
GRADES = {"A": "A, use it", "B": "B, keep a part", "C": "C, learn and drop"}

LESSONS_INTRO = """# Graded lessons from {total:,} product videos

One lesson per video. The videos were viewed as still frames, not played with sound. Grades are one reviewer's judgement:

- **A, use it** ({A}): clear idea, good product picture.
- **B, keep a part** ({B}): one good thing, one clear fault.
- **C, learn and drop** ({C}): weak, but the reason teaches something.

{N} more videos were viewed and set aside as off topic, and {R} turned out to be repeats. They are only in the raw notes.
A lesson fits the product it came from. Check `senior-direction.md` before moving it to another kind of product.

**Where the videos come from**

| ID starts with | Source |
|---|---|
| SD, HH | AI commercials, Hugging Face `GokuScraper/seedance-2-prompts-datasets` |
| YF, YS | AI clips made from shop photos, `YF789/sora2`. The two rounds numbered them differently, so a few of the 22 YS clips may also appear as YF |
| PX | Real stock product footage, `zengxianyu/open-sora-pexels-subset` |
| V, followed by a letter or 3 | Veo clips, `artificialguybr/veo3-video-prompts` |
| AD | Real brand ads, `TsinghuaC3I/AdsQA` |
| MV, KB, OM | Brand film and small sample sets |

"""

PLAYBOOK_INTRO = """# AI product marketing playbook: the whole guide in one file

A reading and pasting copy, built from the files in `ai-product-marketing/` by `tools/build.py`. Edit those files, not this one.
File names mentioned below are parts of this playbook or files in that folder. Prompts have not been test-run in Google Flow.

"""

LOCAL_PLAYBOOK_INTRO = """# Sri Lankan product films: the playbook

Every guide in the Sri Lankan skill on one page, for reading or pasting into another tool. Built by `tools/build.py` from `sri-lanka-product-films/`. To change anything, edit the guide and rebuild.

"""


def read_notes():
    """Return (id, category, grade, lesson) for every note in the raw files."""
    notes = []
    for name in ("notes-ad-videos.txt", "notes-real-ads.txt"):
        for line in (VIDEOS / "raw" / name).read_text().splitlines():
            if line.strip():
                ref, category, grade, lesson = (line.split("|", 3) + [""])[:4]
                notes.append((ref, category.split("(")[0].strip(), grade.strip()[:1], lesson.strip()))
    for line in (VIDEOS / "raw" / "notes-movement.txt").read_text().splitlines():
        ref, category, grade, person, camera, light, _set, _device, lesson = line.split("|")
        who = "person" if person == "Y" else "no person"
        notes.append((ref, category, grade, f"{lesson.strip()} [{who}, camera: {camera}, light: {light}]"))
    return notes


def build_lessons():
    notes = read_notes()
    counts = Counter(grade for _, _, grade, _ in notes)
    groups = defaultdict(list)
    for note in notes:
        if note[2] in GRADES:
            groups[CATEGORIES.get(note[1], "Story and other")].append(note)
    out = LESSONS_INTRO.format(total=sum(map(len, groups.values())), **{g: counts[g] for g in "ABCNR"})
    for category, items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        out += f"## {category} ({len(items)})\n\n"
        for grade, title in GRADES.items():
            chosen = [n for n in items if n[2] == grade]
            if chosen:
                out += f"### {title} ({len(chosen)})\n\n"
                out += "".join(f"- `{ref}` {lesson}\n" for ref, _, _, lesson in chosen) + "\n"
    (VIDEOS / "graded-lessons.md").write_text(out)


def demote_headings(text):
    """Push headings down one level, leaving fenced prompts alone."""
    parts = re.split(r"(```.*?```)", text, flags=re.S)
    return "".join(p if p.startswith("```") else re.sub(r"(?m)^(#{1,5}) ", r"#\1 ", p) for p in parts)


def slug(title):
    """Return the anchor GitHub gives a heading."""
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def build_playbook():
    skill = (SKILL / "SKILL.md").read_text()
    core = skill[skill.index("## Core principles"):skill.index("## Workflow")]
    craft = skill[skill.index("## Prompt stylings"):skill.index("## Reference files")]
    guides = [demote_headings((REFS / f"{name}.md").read_text()).strip() for name in PLAYBOOK_FILES]
    titles = re.findall(r"(?m)^## (.+)$", core + craft) + [guide.split("\n")[0].lstrip("# ") for guide in guides]
    contents = "".join(f"- [{title}](#{slug(title)})\n" for title in titles)
    out = PLAYBOOK_INTRO + "## Contents of this playbook\n\n" + contents + "\n" + core + craft
    out += "".join(f"\n---\n\n{guide}\n" for guide in guides)
    (ROOT / "docs" / "playbook.md").write_text(out)


def build_local_playbook():
    skill = (LOCAL_SKILL / "SKILL.md").read_text()
    core = skill[skill.index("## What this skill believes"):skill.index("## Reference files")]
    guides = [demote_headings((LOCAL_SKILL / "references" / f"{name}.md").read_text()).strip() for name in LOCAL_FILES]
    titles = re.findall(r"(?m)^## (.+)$", core) + [guide.split("\n")[0].lstrip("# ") for guide in guides]
    contents = "".join(f"- [{title}](#{slug(title)})\n" for title in titles)
    out = LOCAL_PLAYBOOK_INTRO + "## Contents of this playbook\n\n" + contents + "\n" + core
    out += "".join(f"\n---\n\n{guide}\n" for guide in guides)
    (ROOT / "docs" / "sri-lanka-playbook.md").write_text(out)


def read_strategies():
    """Return (number, name, one-shot or cuts, best for, file name), sorted by number."""
    found = []
    modes = re.split(r"(?m)^## (?=\d+\. )", (REFS / "modes.md").read_text())[1:]
    for mode in modes:
        number, name = mode.split("\n")[0].split(". ", 1)
        best = re.search(r"\*\*Best for:\*\* (.+?)(?:\n\n|$)", mode, flags=re.S)
        best = " ".join(best[1].split()) if best else ""
        found.append((int(number), name, "", re.split(r" — |\. ", best)[0].rstrip("."), "modes"))
    pattern = re.compile(r"(?m)^(\d+)\. \*\*(.+?)\*\* `([1+])` (.*)$")
    for file in STRATEGY_FILES:
        for number, name, shots, rest in pattern.findall((REFS / f"{file}.md").read_text()):
            best = re.search(r"\*([^*]+)\*", rest)
            found.append((int(number), name, shots, best[1].rstrip(".") if best else "", file))
    return sorted(found)


def build_index():
    rows = read_strategies()
    out = (
        f"# Strategy index: all {len(rows)} ideas\n\n"
        "Find an idea here, then open its file for how it is shot and how it sounds. Built by `tools/build.py`.\n\n"
        "**One shot** works as a single clip. **Cuts** needs two or more shots. Numbers 1 to 13 are full modes with their own structure.\n\n"
        "| No. | Idea | Shots | Best for | Details |\n|---:|---|---|---|---|\n"
    )
    label = {"1": "One shot", "+": "Cuts", "": "Full mode"}
    for number, name, shots, best, file in rows:
        link = f"[{file}](../ai-product-marketing/references/{file}.md)"
        out += f"| {number} | {name} | {label[shots]} | {best or 'See details'} | {link} |\n"
    (ROOT / "docs" / "strategy-index.md").write_text(out)


def build_zip(folder):
    """Write one uploadable skill with fixed dates, so an unchanged skill gives an unchanged zip."""
    target = ROOT / "download" / f"{folder.name}.zip"
    target.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob("*.md")):
            info = zipfile.ZipInfo(str(path.relative_to(ROOT)), (2026, 12, 25, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())


if __name__ == "__main__":
    build_lessons()
    build_playbook()
    build_local_playbook()
    build_index()
    build_zip(SKILL)
    build_zip(LOCAL_SKILL)
    print("Built graded lessons, both playbooks, strategy index and both zips.")
