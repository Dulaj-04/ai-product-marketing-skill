"""Check the repository: links, file names, strategy numbers, counts, guide lists, skill description and zip.

Run from anywhere: python3 tools/check.py
"""
import re
import sys
import zipfile
from pathlib import Path

from build import PLAYBOOK_FILES, ROOT, SKILL, read_strategies

problems = []
pages = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and "sources" not in p.parts]
file_names = {p.name for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts}

for page in pages:
    text = re.sub(r"```.*?```", "", page.read_text(), flags=re.S)
    where = page.relative_to(ROOT)
    links = re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'(?:src|href)="([^"]+)"', text)
    for link in links:
        target = link.split("#")[0]
        if target and not re.match(r"[a-z]+:", target) and not (page.parent / target).exists():
            problems.append(f"{where}: broken link {link}")
    for name in re.findall(r"`[\w./-]*?([\w-]+\.(?:md|txt|csv|py|zip))`", text):
        if name not in file_names:
            problems.append(f"{where}: names a missing file {name}")

numbers = [row[0] for row in read_strategies()]
if numbers != list(range(1, len(numbers) + 1)):
    problems.append("strategy numbers have a gap or a repeat")

for page in ("README.md", "docs/README.md", "docs/what-we-learned.md"):
    for count in re.findall(r"(\d+) ideas", (ROOT / page).read_text()):
        if int(count) != len(numbers):
            problems.append(f"{page}: says {count} ideas, there are {len(numbers)}")

front = (ROOT / "README.md").read_text()
skill = (SKILL / "SKILL.md").read_text()
guides = sorted(p.stem for p in (SKILL / "references").glob("*.md"))
for guide in guides:
    if f"`references/{guide}.md` |" not in skill:
        problems.append(f"{SKILL.name}/SKILL.md: the guide list leaves out {guide}.md")
    if f"{SKILL.name}/references/{guide}.md)" not in front:
        problems.append(f"README.md: does not link {SKILL.name} {guide}.md")
if guides != sorted(PLAYBOOK_FILES):
    problems.append(f"tools/build.py: the file list does not match the guides in {SKILL.name}")
if f"{len(guides)} guides" not in front:
    problems.append(f"README.md: the folder list should say {len(guides)} guides for {SKILL.name}")
description = re.search(r'(?m)^description: "(.*)"$', skill)
if not description or len(description[1]) > 1024:
    problems.append(f"{SKILL.name}/SKILL.md description is missing or longer than 1,024 characters")
with zipfile.ZipFile(ROOT / "download" / f"{SKILL.name}.zip") as archive:
    zipped = {name: archive.read(name) for name in archive.namelist()}
if zipped != {str(p.relative_to(ROOT)): p.read_bytes() for p in SKILL.rglob("*.md")}:
    problems.append(f"the {SKILL.name} zip is out of date, run tools/build.py")

studies = (ROOT / "research" / "written-studies" / "README.md").read_text()
read = sum(int(n) for n in re.findall(r"(?m)^\| \d+ \| (\d+) \|", studies))
for page in ("README.md", "research/README.md"):
    if str(read) not in (ROOT / page).read_text():
        problems.append(f"{page}: the written studies add up to {read} references")

print("\n".join(problems) or f"All good: {len(pages)} pages checked, {len(numbers)} strategies in order.")
sys.exit(bool(problems))
