import json
import subprocess
import os
from pathlib import Path

batches_path = r'd:\hack\.ua\intermediate\batches.json'
with open(batches_path, 'r', encoding='utf-8') as f:
    batches = json.load(f)['batches']

print(f"Running extract-structure on {len(batches)} batches...")
skill_dir = r'C:\Users\thesh\.gemini\config\plugins\understand-anything\skills\understand'
script_path = os.path.join(skill_dir, 'extract-structure.mjs')

for b in batches:
    idx = b['batchIndex']
    inp_path = rf'd:\hack\.ua\tmp\input-{idx}.json'
    out_path = rf'd:\hack\.ua\tmp\extracted-{idx}.json'
    inp = {
        'projectRoot': r'd:\hack',
        'batchFiles': b['files'],
        'batchImportData': b['batchImportData']
    }
    with open(inp_path, 'w', encoding='utf-8') as f:
        json.dump(inp, f)
    cmd = ['node', script_path, inp_path, out_path]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"Batch {idx} error: {res.stderr[:200]}")
    else:
        print(f"Batch {idx} ({len(b['files'])} files) extracted OK.")
