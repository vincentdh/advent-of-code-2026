import argparse
from collections import defaultdict, deque

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

type Graph = defaultdict[str, set[str]]

graph: Graph = defaultdict(set)

parser = argparse.ArgumentParser(
    prog="Part2",
    description="Advent of code 2026 - day 6 - part 2",
)

parser.add_argument(
    "-t", "--test", action="store_true", help="Use test input instead of real input"
)
parser.add_argument("-g", "--graph", action="store_true", help="Display the graph")

args = parser.parse_args()

fixed: dict[str, tuple[int, int]]

if args.test:
    input_file = "test.txt"
    fixed = {
        "1": (11, 20),
        "2": (10, 22),
        "3": (12, 20),
    }
    search_point = "7"
    center_should_be = "6"
else:
    input_file = "input.txt"
    fixed = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }
    search_point = "2026"
    center_should_be = "596"


def add_edge(a: str, b: str) -> None:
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


with open(input_file, encoding="utf-8") as f:
    for line in f:
        a, neighbors = line.strip().split("-")
        for neighbor in neighbors.split(","):
            add_edge(a, neighbor)

graph_center = get_center(graph)

G: "nx.Graph[str]" = nx.Graph()
G.add_edges_from((a, b) for a, nbrs in graph.items() for b in nbrs)


def dist(s: str) -> dict[str, int]:
    return nx.single_source_shortest_path_length(G, s)


corners = [n for n in G if G.degree(n) == 2]
d0 = dist(corners[0])
k1 = min(corners[1:], key=lambda n: d0[n])
d1 = dist(k1)
w = d0[k1]
lat = {n: ((d0[n] - d1[n] + w) // 2, (d0[n] + d1[n] - w) // 2) for n in G}


M = np.array([[*lat[n], 1] for n in fixed])
R = np.array(list(fixed.values()), dtype=float)
X, *_ = np.linalg.lstsq(M, R, rcond=None)

pos = {n: tuple(np.round(np.array([*lat[n], 1]) @ X, 6)) for n in G}

found_point = pos.get(search_point)

if found_point is None:
    print(f"Point #{search_point} not found in the graph.")
else:
    print(
        f"Position of #{search_point}: ({int(found_point[0])}, {int(found_point[1])})"
    )

if args.graph:
    center = nx.center(G)
    colors = [
        "orange"
        if n == search_point
        else "green"
        if n in fixed
        else "red"
        if n in center
        else "lightblue"
        for n in G
    ]
    nx.draw(G, pos, with_labels=True, node_size=100, font_size=6, node_color=colors)
    ax = plt.gca()
    ax.set_axis_on()
    ax.tick_params(left=True, bottom=True, labelleft=True, labelbottom=True)
    ax.grid(True)
    plt.show()
