import csv,json
from collections import defaultdict,deque
from pathlib import Path

def impact(edges,source):
    graph=defaultdict(list)
    for left,right in edges: graph[left].append(right)
    found=set(); queue=deque([source])
    while queue:
        current=queue.popleft()
        for target in graph[current]:
            if target not in found: found.add(target); queue.append(target)
    return sorted(found)

def run(source,destination):
    edges=[(r['source'],r['target']) for r in csv.DictReader(open(source,newline=''))]
    nodes=sorted({n for edge in edges for n in edge})
    result={'nodes':nodes,'edges':[{'source':a,'target':b} for a,b in edges],'downstream_impact':{n:impact(edges,n) for n in nodes}}
    Path(destination).write_text(json.dumps(result,indent=2)); return result
