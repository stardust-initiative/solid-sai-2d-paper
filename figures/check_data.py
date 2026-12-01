#!/usr/bin/env python3
"""Check figure-data coverage and checksums; no plotting/model dependencies."""
from pathlib import Path
import hashlib
import json

root = Path(__file__).resolve().parent
manifest = json.loads((root / 'manifest.json').read_text())
expected = {f'{i:02d}' for i in range(1, 14)} | {f'{p}{i}' for p,n in [('A',4),('B',4),('S',13)] for i in range(1,n+1)}
assert len(manifest['figures']) == 34
assert {e['figure'] for e in manifest['figures']} == expected
referenced = {name for e in manifest['figures'] for name in e['files']} | {manifest['table_s1']}
assert referenced == set(manifest['files'])
assert referenced == {str(p.relative_to(root)) for p in (root/'data').rglob('*') if p.is_file()}
for name, record in manifest['files'].items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest() == record['sha256'], name
print(f'PASS: 34 figures, Table S1, {len(referenced)} digested data files; all checksums match')
