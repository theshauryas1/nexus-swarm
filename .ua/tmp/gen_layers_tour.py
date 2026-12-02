import json
from pathlib import Path

graph = json.load(open(r'd:\hack\.ua\intermediate\assembled-graph.json', encoding='utf-8'))
file_types = {'file', 'config', 'document', 'service', 'pipeline', 'table', 'schema', 'resource', 'endpoint'}
file_nodes = [n for n in graph['nodes'] if n['type'] in file_types]
print(f"Total file nodes to classify: {len(file_nodes)}")

layers_def = [
    {
        "id": "layer:governance",
        "name": "Multi-Agent Governance & Engines",
        "description": "Executive/worker hierarchies, AutoGen agents, dynamic model routing, and AST guardrails.",
        "match": lambda p: any(x in p for x in ['engine', 'agent', 'router', 'guardrail', 'memory', 'worker', 'executor'])
    },
    {
        "id": "layer:api",
        "name": "Backend API & Services",
        "description": "FastAPI REST/WebSocket application endpoints, schemas, and backend core utilities.",
        "match": lambda p: 'backend' in p and not any(x in p for x in ['test', 'report']) and ('api' in p or 'main.py' in p or 'server' in p or 'service' in p or 'schema' in p or 'model' in p or 'util' in p or 'core' in p or 'config' in p or 'database' in p)
    },
    {
        "id": "layer:frontend",
        "name": "Frontend Web Application",
        "description": "React user interface, dashboards, real-time agent telemetry, and visualizations.",
        "match": lambda p: 'frontend' in p
    },
    {
        "id": "layer:testing",
        "name": "Evaluation & Test Benchmark Suite",
        "description": "107-task benchmark runner, pytest integration suites, and live attack resilience tests.",
        "match": lambda p: 'test' in p or 'benchmark' in p or 'poll_' in p or 'check_' in p
    },
    {
        "id": "layer:reports",
        "name": "Benchmark & Resilience Reports",
        "description": "Automated evaluation audit logs, vulnerability test traces, and performance records.",
        "match": lambda p: 'report' in p or 'codex_tmp' in p
    },
    {
        "id": "layer:brag",
        "name": "Launch Media & Visual Assets",
        "description": "Hyperframes project demo video compositions, audio tracks, and launch materials.",
        "match": lambda p: 'brag' in p
    },
    {
        "id": "layer:infrastructure",
        "name": "Infrastructure & Deployment",
        "description": "Docker container definitions, Docker Compose, Nginx reverse proxy, and GCP deploy scripts.",
        "match": lambda p: 'docker' in p.lower() or 'nginx' in p or 'deploy' in p or p.startswith('.') or p.endswith(('.yml', '.yaml', '.toml', '.clangd', 'txt'))
    },
    {
        "id": "layer:documentation",
        "name": "Documentation & Architecture Specs",
        "description": "Architecture blueprints, API contracts, memory engine specifications, and developer notes.",
        "match": lambda p: p.endswith('.md') or 'doc' in p
    }
]

classified = {l['id']: [] for l in layers_def}
unclassified = []

for fn in file_nodes:
    fpath = fn['filePath']
    assigned = False
    for l in layers_def:
        if l['match'](fpath):
            classified[l['id']].append(fn['id'])
            assigned = True
            break
    if not assigned:
        classified['layer:governance'].append(fn['id'])

final_layers = []
total_assigned = 0
for l in layers_def:
    nids = classified[l['id']]
    total_assigned += len(nids)
    final_layers.append({
        "id": l['id'],
        "name": l['name'],
        "description": l['description'],
        "nodeIds": nids
    })
    print(f"Layer {l['id']}: {len(nids)} files")

print(f"Total files assigned across layers: {total_assigned} / {len(file_nodes)}")

# Tour
tour = [
    {
        "order": 1,
        "title": "NexusSwarm Architecture & Overview",
        "description": "Understand the 28-agent hierarchical governance architecture and evaluation metrics.",
        "nodeIds": ["document:README.md", "document:architecture.md"]
    },
    {
        "order": 2,
        "title": "Hierarchical Multi-Agent Governance",
        "description": "Explore the executive, manager, and worker agent orchestration layers.",
        "nodeIds": [fn['id'] for fn in file_nodes if 'agent' in fn['filePath'] or 'engine' in fn['filePath']][:4]
    },
    {
        "order": 3,
        "title": "Dynamic Model Router (NVIDIA NIM)",
        "description": "Learn how the model router cuts task latency by 62% by dispatching right-sized models.",
        "nodeIds": [fn['id'] for fn in file_nodes if 'router' in fn['filePath']][:2]
    },
    {
        "order": 4,
        "title": "Enterprise Guardrails & AST Validation",
        "description": "Inspect defense mechanisms preventing prompt injection, secret leakage, and hallucinated imports.",
        "nodeIds": [fn['id'] for fn in file_nodes if 'guardrail' in fn['filePath'] or 'security' in fn['filePath'].lower()][:3]
    },
    {
        "order": 5,
        "title": "Memory Engine & State Synchronization",
        "description": "Study hierarchical memory, task context retention, and cost tracking across agent cycles.",
        "nodeIds": [fn['id'] for fn in file_nodes if 'memory' in fn['filePath']][:3]
    },
    {
        "order": 6,
        "title": "FastAPI Backend & WebSocket Channels",
        "description": "Review API endpoints, streaming telemetry, and AutoGen task execution triggers.",
        "nodeIds": [fn['id'] for fn in file_nodes if 'backend' in fn['filePath'] and ('api' in fn['filePath'] or 'main.py' in fn['filePath'])][:3]
    },
    {
        "order": 7,
        "title": "React Frontend & Observability UI",
        "description": "Explore the real-time operational dashboard for swarm inspection and human-in-the-loop controls.",
        "nodeIds": [fn['id'] for fn in file_nodes if 'frontend' in fn['filePath']][:3]
    },
    {
        "order": 8,
        "title": "107-Task Benchmark & Resilience Testing",
        "description": "Examine the 9-category benchmark test suite and vulnerability attack resilience reports.",
        "nodeIds": [fn['id'] for fn in file_nodes if 'test' in fn['filePath']][:3]
    }
]

# Ensure valid nodeIds in tour
all_file_node_ids = set(fn['id'] for fn in file_nodes)
clean_tour = []
for step in tour:
    valid_ids = [nid for nid in step['nodeIds'] if nid in all_file_node_ids]
    if valid_ids:
        clean_tour.append({
            "order": len(clean_tour) + 1,
            "title": step['title'],
            "description": step['description'],
            "nodeIds": valid_ids
        })

with open(r'd:\hack\.ua\intermediate\layers.json', 'w', encoding='utf-8') as f:
    json.dump(final_layers, f, indent=2)

with open(r'd:\hack\.ua\intermediate\tour.json', 'w', encoding='utf-8') as f:
    json.dump(clean_tour, f, indent=2)

print("Saved layers.json and tour.json for NexusSwarm")
