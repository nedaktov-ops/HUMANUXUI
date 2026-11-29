#!/usr/bin/env python3
"""Regenerate MASTER-RESEARCH-TABLE.md from the ten canonical path files."""
from pathlib import Path
import hashlib, sys
root = Path(__file__).resolve().parent.parent
files = [root / 'research' / f'paths-{a:02d}-{b:02d}.md' for a, b in
         [(1,5),(6,10),(11,15),(16,20),(21,25),(26,30),(31,35),(36,40),(41,45),(46,50)]]
parts = ["# HUMANUXUI — Master Research Table (all 50 paths)", "",
         "Generated from the ten `research/paths-*.md` files. Do not hand-edit.", "",
         "Files combined: " + ", ".join(p.name for p in files), "", "---", ""]
for p in files:
    parts += [p.read_text(encoding='utf-8').rstrip(), "", "---", ""]
out = "\n".join(parts).rstrip() + "\n"
target = root / 'research' / 'MASTER-RESEARCH-TABLE.md'
target.write_text(out, encoding='utf-8')
print("generated:", target.relative_to(root), "lines=", out.count("\n"),
      "sha256=", hashlib.sha256(out.encode()).hexdigest()[:16])
