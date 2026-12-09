#!/usr/bin/env python3
import argparse
from typing import TypedDict

parser = argparse.ArgumentParser(
                    prog='Part 1',
                    description='Advent of code 2026 - day 7 - part 1',
                    )

parser.add_argument('-t', '--test', action='store_true', help='Use test input instead of real input')


class NodeDict(TypedDict, total=False):
    at: tuple[int, int]
    deps: list[str]
    dx: int
    dy: int

class CoordinateError(Exception):
    pass

class DependencyError(Exception):
    pass

input = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

nodes: dict[str, NodeDict] = {}
cache: set[str] = set()
pending: set[str] = set()

args = parser.parse_args()

def buildNodes():
    source = input if args.test else open("input.txt").read()
    for line in source.strip().splitlines():
        line = line.strip()
        if "is at" in line:
            nodeId = line.split()[0]
            nodes[nodeId] = {
                "at": (int(line.split()[3].split(",")[0]), int(line.split()[3].split(",")[1]))
            }
        elif "is between" in line:
            parts = line.split()
            nodes[parts[0]] = {"deps":[parts[3], parts[5]]}
        elif "is +" in line or "is -" in line:
            nodeId = line.split()[0]
            dep = line.split()[4]
            nodes[nodeId] = {
                "dx": int(line.split()[2].split(",")[0]), 
                "dy": int(line.split()[2].split(",")[1]), 
                "deps":[dep]
            }

def calcBetween(nodeId: str):
    if "deps" not in nodes[nodeId]:
        raise DependencyError(f"Node {nodeId} has no dependencies")
    
    deps = nodes.get(nodeId,{}).get("deps", [])
    
    if len(deps) != 2:
        raise DependencyError(f"Node {nodeId} has {len(deps)} dependencies, expected 2")
    
    dep1 = deps[0]
    dep2 = deps[1]

    x1, y1 = nodes.get(dep1, {}).get("at", (-1, -1))
    x2, y2 = nodes.get(dep2, {}).get("at", (-1, -1))

    if (x1, y1) == (-1, -1) or (x2, y2) == (-1, -1):
        raise CoordinateError(f"One of the dependencies {dep1} or {dep2} has invalid coordinates")

    midX = (x1 + x2) // 2
    midY = (y1 + y2) // 2
    
    nodes[nodeId]["at"] = (midX, midY)

def calcFrom(nodeId: str):
    deps = nodes.get(nodeId, {}).get("deps", [])
    dep = deps[0]
    dx = nodes.get(nodeId,{}).get("dx",-1)
    dy = nodes.get(nodeId,{}).get("dy",-1)
    
    x, y = nodes.get(dep, {}).get("at", (-1,-1))
        
    if (x, y) == (-1, -1):
        raise CoordinateError(f"Dependency {dep} has invalid coordinates")
        
    newX = x + dx
    newY = y + dy
    
    nodes[nodeId]["at"] = (newX, newY)

def resolveNode(nodeId: str):
    if nodeId in cache:
        return nodes.get(nodeId, {}).get("at", (-1, -1))
    if nodeId in pending:
        raise CoordinateError(f"Cycle detected at {nodeId}")
    if nodeId not in nodes:
        raise CoordinateError(f"Unknown node: {nodeId}")
    
    pending.add(nodeId)
    
    deps = nodes.get(nodeId, {}).get("deps", [])
    
    for dep in deps:
        resolveNode(dep)

    
    if len(nodes.get(nodeId, {}).get("deps", [])) == 2:
        calcBetween(nodeId)
    elif "dx" in nodes.get(nodeId, {}) and "dy" in nodes.get(nodeId, {}):
        calcFrom(nodeId)
    
    pending.remove(nodeId)
    cache.add(nodeId)
    
    return nodes.get(nodeId, {}).get("at", (-1, -1))

buildNodes()

shovel = resolveNode("SHOVEL")

print(f"SHOVEL is at\n{shovel[0]},{shovel[1]}")
