from collections import defaultdict, deque

type Graph = defaultdict[str, set[str]]

graph: Graph = defaultdict(set)


def add_edge(a: str, b: str) -> None:
    print(f"Adding edge between {a} and {b}")
    graph[a].add(b)
    graph[b].add(a)


def bfs(g: Graph, start: str) -> dict[str, int]:
    dist: dict[str, int] = {start: 0}
    q: deque[str] = deque([start])
    while q:
        node = q.popleft()
        for neighbor in g[node]:
            if neighbor not in dist:
                dist[neighbor] = dist[node] + 1
                q.append(neighbor)
    return dist


def get_center(g: Graph) -> str:
    return min(g, key=lambda n: max(bfs(g, n).values()))


with open("input.txt", encoding="utf-8") as f:
    for line in f:
        print(f"Processing line: {line.strip()}")
        a, neighbors = line.strip().split('-')
        print(f"Adding edges for {a} with neighbors {neighbors}")
        for neighbor in neighbors.split(','):
            add_edge(a, neighbor)


print(f"Center of the graph: {get_center(graph)}")