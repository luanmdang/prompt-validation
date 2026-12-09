"""Check the hashes of the bundled reproduction inputs."""
import hashlib
import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
for entry in json.loads((root/'data/manifest.json').read_text())['artifacts']:
    path=root/entry['path']
    if hashlib.sha256(path.read_bytes()).hexdigest()!=entry['sha256']:
        raise SystemExit(f'Checksum mismatch: {entry["path"]}')
    print('OK',entry['path'])
