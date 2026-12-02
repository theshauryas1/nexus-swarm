import json
import os
import ast
from pathlib import Path

batches_path = r'd:\hack\.ua\intermediate\batches.json'
with open(batches_path, 'r', encoding='utf-8') as f:
    batches = json.load(f)['batches']

print(f"Generating batch files for {len(batches)} batches...")

def get_py_summary(file_path):
    try:
        content = Path(file_path).read_text(encoding='utf-8')
        tree = ast.parse(content)
        doc = ast.get_docstring(tree)
        if doc:
            first_line = doc.strip().split('\n')[0]
            if len(first_line) > 5:
                return first_line
    except Exception:
        pass
    stem = Path(file_path).stem.replace('_', ' ')
    return f"Module providing {stem} functionality for NexusSwarm."

def get_ts_summary(file_path):
    stem = Path(file_path).stem.replace('_', ' ').replace('-', ' ')
    return f"TypeScript component/utility implementing {stem}."

for b in batches:
    idx = b['batchIndex']
    ext_path = rf'd:\hack\.ua\tmp\extracted-{idx}.json'
    with open(ext_path, 'r', encoding='utf-8') as f:
        ext = json.load(f)
    nodes = []
    edges = []

    for r in ext['results']:
        fpath = r['path']
        fcat = r.get('fileCategory', 'code')
        lang = r.get('language', '')

        if fcat == 'config':
            ntype = 'config'
            nid = f'config:{fpath}'
        elif fcat == 'docs':
            ntype = 'document'
            nid = f'document:{fpath}'
        elif fcat == 'infra':
            ntype = 'service'
            nid = f'service:{fpath}'
        elif fcat == 'data':
            ntype = 'schema' if fpath.endswith(('.json', '.sql')) else 'resource'
            nid = f'{ntype}:{fpath}'
        else:
            ntype = 'file'
            nid = f'file:{fpath}'

        full_path = Path(r'd:\hack') / fpath
        if full_path.suffix == '.py':
            summary = get_py_summary(full_path)
        elif full_path.suffix in ['.ts', '.tsx', '.js', '.jsx']:
            summary = get_ts_summary(full_path)
        elif fpath == 'Dockerfile' or 'docker' in fpath.lower():
            summary = f"Container configuration {Path(fpath).name} for NexusSwarm services."
        elif full_path.suffix == '.md':
            summary = f"Documentation: {Path(fpath).stem.replace('_', ' ').title()}."
        else:
            summary = f"{ntype.capitalize()} {Path(fpath).name} in NexusSwarm."

        tags = [ntype]
        if lang:
            tags.append(lang)
        if 'backend' in fpath:
            tags.append('backend')
        if 'frontend' in fpath:
            tags.append('frontend')
        if 'engine' in fpath:
            tags.append('engine')
        if 'router' in fpath:
            tags.append('model-router')
        if 'guardrail' in fpath:
            tags.append('guardrail')
        if 'memory' in fpath:
            tags.append('memory')
        if 'test' in fpath:
            tags.append('testing')
        if 'agent' in fpath:
            tags.append('agentic')
        if 'deploy' in fpath:
            tags.append('devops')

        complexity = 'simple'
        if r.get('totalLines', 0) > 200:
            complexity = 'complex'
        elif r.get('totalLines', 0) > 60:
            complexity = 'moderate'

        file_node = {
            'id': nid,
            'type': ntype,
            'name': Path(fpath).name,
            'filePath': fpath,
            'summary': summary,
            'tags': list(dict.fromkeys(tags))[:5],
            'complexity': complexity
        }
        nodes.append(file_node)

        # Functions
        for fn in r.get('functions', []):
            fn_name = fn['name']
            fn_id = f'function:{fpath}:{fn_name}'
            lr = [fn.get('startLine', 1), fn.get('endLine', fn.get('startLine', 1))]
            fn_node = {
                'id': fn_id,
                'type': 'function',
                'name': fn_name,
                'filePath': fpath,
                'lineRange': lr,
                'summary': f"Function {fn_name} implemented in {Path(fpath).name}.",
                'tags': ['function', lang, Path(fpath).stem.replace('_', '-')],
                'complexity': 'moderate' if (lr[1] - lr[0]) > 30 else 'simple'
            }
            nodes.append(fn_node)
            edges.append({
                'source': nid,
                'target': fn_id,
                'type': 'contains',
                'direction': 'forward',
                'weight': 1.0
            })

        # Classes
        for cls in r.get('classes', []):
            cls_name = cls['name']
            cls_id = f'class:{fpath}:{cls_name}'
            lr = [cls.get('startLine', 1), cls.get('endLine', cls.get('startLine', 1))]
            cls_node = {
                'id': cls_id,
                'type': 'class',
                'name': cls_name,
                'filePath': fpath,
                'lineRange': lr,
                'summary': f"Class {cls_name} implementing core architecture in {Path(fpath).name}.",
                'tags': ['class', lang, Path(fpath).stem.replace('_', '-')],
                'complexity': 'complex' if (lr[1] - lr[0]) > 60 else 'moderate'
            }
            nodes.append(cls_node)
            edges.append({
                'source': nid,
                'target': cls_id,
                'type': 'contains',
                'direction': 'forward',
                'weight': 1.0
            })

        # Imports
        imports = b['batchImportData'].get(fpath, [])
        for imp in imports:
            target_id = f'file:{imp}'
            edges.append({
                'source': nid,
                'target': target_id,
                'type': 'imports',
                'direction': 'forward',
                'weight': 0.8
            })

    out_file = rf'd:\hack\.ua\intermediate\batch-{idx}.json'
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump({'nodes': nodes, 'edges': edges}, f, indent=2)
    print(f"Wrote batch-{idx}.json: {len(nodes)} nodes, {len(edges)} edges")
