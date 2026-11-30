#!/usr/bin/env python3
"""Validate repository packaging without running skill workflows or external services."""
import ast
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
errors = []
skills = sorted(ROOT.glob('*/SKILL.md'))
for skill in skills:
    text = skill.read_text()
    frontmatter = re.match(r'\A---\n(.*?)\n---(?:\n|$)', text, re.S)
    if not frontmatter:
        errors.append(f'{skill.relative_to(ROOT)}: missing frontmatter')
        continue
    for field in ('name', 'description'):
        value = re.search(rf'^{field}: *([^\n]+)', frontmatter[1], re.M)
        if not value or not value[1].strip():
            errors.append(f'{skill.relative_to(ROOT)}: missing {field}')
        elif not value[1].lstrip().startswith(('"', "'", '|', '>')) and re.search(r':(?:\s|$)', value[1]):
            errors.append(f'{skill.relative_to(ROOT)}: quote {field} containing colon followed by whitespace')
    name = re.search(r'^name:\s*(.+)$', frontmatter[1], re.M)
    if name and name[1].strip() != skill.parent.name:
        errors.append(f'{skill.relative_to(ROOT)}: name differs from directory')

for path in ROOT.rglob('*'):
    if '.git' in path.relative_to(ROOT).parts:
        continue
    if path.is_symlink():
        errors.append(f'{path.relative_to(ROOT)}: symlink is not portable')
        continue
    if not path.is_file() or path.suffix not in ('.md', '.py', '.js', '.css', '.html', '.yaml', '.yml'):
        continue
    text = path.read_text()
    if re.search(r'/(?:Users|home)/[^/\s]+/', text):
        errors.append(f'{path.relative_to(ROOT)}: personal absolute path')
    if path.suffix == '.py':
        try:
            ast.parse(text, filename=str(path))
        except SyntaxError as exc:
            errors.append(str(exc))
    if path.suffix == '.md':
        # Only actual Markdown links; ignore examples inside fenced code blocks.
        prose = re.sub(r'^```[^\n]*\n.*?^```\s*$', '', text, flags=re.M | re.S)
        for href in re.findall(r'\[[^\]]*\]\(([^)]+)\)', prose):
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', href) or href.startswith('#'):
                continue
            target = unquote(href.split('#', 1)[0])
            if target:
                resolved = (path.parent / target).resolve()
                if not resolved.exists():
                    errors.append(f'{path.relative_to(ROOT)}: missing linked resource {target}')
                for skill in skills:
                    if path.is_relative_to(skill.parent) and not resolved.is_relative_to(skill.parent):
                        errors.append(f'{path.relative_to(ROOT)}: link leaves installable skill folder: {target}')

if not skills:
    errors.append('No skills found')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print(f'PASS: {len(skills)} skills; metadata, linked files, Python syntax and portable paths.')
print('Not executed: skill workflows, external APIs, video render, spreadsheet calculations.')
