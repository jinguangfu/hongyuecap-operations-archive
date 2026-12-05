import json, os, sys
base=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
nodes=json.load(open(os.path.join(base,'graph/nodes.json'),encoding='utf-8'))['nodes']
edges=json.load(open(os.path.join(base,'graph/edges.json'),encoding='utf-8'))['edges']
ids={n['id'] for n in nodes}
missing=[]
for e in edges:
    if e['from'] not in ids: missing.append(e['from'])
    if e['to'] not in ids: missing.append(e['to'])
if missing:
    print('missing nodes:', sorted(set(missing))); sys.exit(1)
print(f'ok: {len(nodes)} nodes, {len(edges)} edges')
