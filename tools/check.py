"""Check the repository: links, file names, strategy numbers, skill description and zip.

Run from anywhere: python3 tools/check.py
"""
import re
import sys
import zipfile
from pathlib import Path

from build import ROOT, SKILL, read_strategies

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

skill = (SKILL / "SKILL.md").read_text()
description = re.search(r'(?m)^description: "(.*)"$', skill)
if not description or len(description[1]) > 1024:
    problems.append("SKILL.md description is missing or longer than 1,024 characters")

with zipfile.ZipFile(ROOT / "download" / "ai-product-marketing.zip") as archive:
    zipped = {name: archive.read(name) for name in archive.namelist()}
current = {str(p.relative_to(ROOT)): p.read_bytes() for p in SKILL.rglob("*.md")}
if zipped != current:
    problems.append("the zip is out of date, run tools/build.py")

print("\n".join(problems) or f"All good: {len(pages)} pages checked, {len(numbers)} strategies in order.")
sys.exit(bool(problems))
