from collections import defaultdict, deque

def downstream_nodes(edges, start):
    graph = defaultdict(list)
    for source, target in edges: graph[source].append(target)
    seen, queue, result = {start}, deque([start]), []
    while queue:
        node = queue.popleft()
        for target in graph[node]:
            if target not in seen:
                seen.add(target); result.append(target); queue.append(target)
    return sorted(result)
