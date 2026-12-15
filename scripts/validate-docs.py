#!/usr/bin/env python3
"""Validate public documentation links without requiring private test workbooks."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def visible_lines(text: str):
    """Exclude fenced command examples when inspecting Markdown structure."""
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            token = marker[1]
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence is None:
            yield number, line


def anchors(path: Path) -> set[str]:
    result = set()
    used: dict[str, int] = {}
    for _, line in visible_lines(path.read_text(encoding='utf-8')):
        heading = re.match(r'^#{1,6}\s+(.+?)(?:\s+#+)?\s*$', line)
        if heading:
            text = re.sub(r'<[^>]+>', '', heading[1]).lower()
            base = re.sub(r'[^\w\- ]', '', text).replace(' ', '-')
            count = used.get(base, 0)
            used[base] = count + 1
            result.add(base if count == 0 else f'{base}-{count}')
        result.update(re.findall(r'\b(?:id|name)=["\']([^"\']+)["\']', line))
    return result


def main() -> int:
    errors = []
    files = sorted(set((ROOT / 'docs').rglob('*.md')) | set((ROOT / 'scripts').glob('*.md'))
                   | {p for p in (ROOT / 'README.md', ROOT / 'CONTRIBUTING.md') if p.exists()})
    ignored_candidates = []
    link_count = 0
    for source in files:
        for number, line in visible_lines(source.read_text(encoding='utf-8')):
            for target in re.findall(r'\]\(([^)]+)\)', line):
                parsed = urlsplit(target)
                if parsed.scheme or target.startswith('//'):
                    continue
                link_count += 1
                location = f'{source.relative_to(ROOT).as_posix()}:{number}'
                destination = (source.parent / unquote(parsed.path)).resolve() if parsed.path else source
                if not destination.is_relative_to(ROOT):
                    errors.append(f'{location}: link leaves the repository: {target}')
                    continue
                if destination.suffix.lower() == '.xlsx':
                    errors.append(f'{location}: link targets an unpublished workbook: {target}')
                    continue
                if not destination.exists():
                    errors.append(f'{location}: missing target: {target}')
                    continue
                if destination.is_dir():
                    destination = destination / 'README.md'
                    if not destination.exists():
                        errors.append(f'{location}: directory has no README: {target}')
                        continue
                ignored_candidates.append(destination.relative_to(ROOT).as_posix())
                if parsed.fragment and destination.suffix.lower() == '.md':
                    if unquote(parsed.fragment) not in anchors(destination):
                        errors.append(f'{location}: missing heading: {target}')

    try:
        tracked = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, check=True).stdout
        for entry in tracked.decode('utf-8').split('\0'):
            if entry.lower().endswith('.xlsx'):
                errors.append(f'Original workbook must not be tracked: {entry}')
        candidates = sorted(set(ignored_candidates))
        if candidates:
            ignored = subprocess.run(['git', 'check-ignore', '--stdin'], cwd=ROOT,
                                     input='\n'.join(candidates) + '\n', encoding='utf-8',
                                     capture_output=True)
            if ignored.returncode not in (0, 1):
                errors.append('Could not check whether linked files are excluded from publication.')
            for entry in ignored.stdout.splitlines():
                errors.append(f'Public documentation links to an ignored file: {entry}')
    except (OSError, subprocess.CalledProcessError) as exc:
        errors.append(f'Git publication checks could not run: {exc}')

    if errors:
        print('\n'.join(errors))
        return 1
    print(f'Validated {len(files)} Markdown files and {link_count} local links; no tracked workbooks or unpublished link targets.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
