import json
import datetime

assembled = json.load(open(r'd:\hack\.ua\intermediate\assembled-graph.json', encoding='utf-8'))
layers = json.load(open(r'd:\hack\.ua\intermediate\layers.json', encoding='utf-8'))
tour = json.load(open(r'd:\hack\.ua\intermediate\tour.normalized.json', encoding='utf-8'))

full_graph = {
    "version": "1.0.0",
    "project": {
        "name": "NexusSwarm",
        "languages": ["python", "typescript", "javascript", "dockerfile", "yaml", "markdown"],
        "frameworks": ["fastapi", "react", "autogen", "nvidia-nim", "pytest"],
        "description": "Hierarchical Multi-Agent Governance & AI Engineering Operating System automating software development with 28 agents and dynamic model routing.",
        "analyzedAt": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "gitCommitHash": ""
    },
    "nodes": assembled["nodes"],
    "edges": assembled["edges"],
    "layers": layers,
    "tour": tour
}

with open(r'd:\hack\.ua\intermediate\assembled-graph.json', 'w', encoding='utf-8') as f:
    json.dump(full_graph, f, indent=2)

with open(r'd:\hack\.ua\knowledge-graph.json', 'w', encoding='utf-8') as f:
    json.dump(full_graph, f, indent=2)

print("Saved assembled-graph.json and knowledge-graph.json for NexusSwarm")
