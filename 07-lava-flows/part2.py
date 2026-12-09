#!/usr/bin/env python3
import argparse
import sys
from fractions import Fraction
from typing import Literal, NotRequired, TypedDict

parser = argparse.ArgumentParser(
    prog="Part 2",
    description="Advent of code 2026 - day 7 - part 2",
)

parser.add_argument(
    "-t", "--test", action="store_true", help="Use test input instead of real input"
)

parser.add_argument("-n", "--node", type=str, default="X", help="Node to resolve")


class NodePosition(TypedDict):
    x: Fraction
    y: Fraction


type DefinitionType = Literal["at", "between", "from"]


class BaseDefinition(TypedDict):
    baseNode: str


class AtDefinition(BaseDefinition):
    type: Literal["at"]


class BetweenDefinition(BaseDefinition):
    type: Literal["between"]
    node1: str
    node2: str


class FromDefinition(BaseDefinition):
    type: Literal["from"]
    node: str
    dx: int
    dy: int


type NodeDefinition = AtDefinition | BetweenDefinition | FromDefinition


class Equation(TypedDict):
    coefs: dict[str, Fraction]
    constant: NodePosition


class ReverseIndex(TypedDict):
    input: list[int]
    output: list[int]
    x: NotRequired[int]
    y: NotRequired[int]


class NodeError(Exception):
    pass


class DefinitionError(Exception):
    pass


testinput = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

args = parser.parse_args()


def createDefinitions(
    source: str,
) -> tuple[dict[int, NodeDefinition], dict[str, ReverseIndex]]:
    definitions: dict[int, NodeDefinition] = {}
    reverseIndex: dict[str, ReverseIndex] = {}

    for index, line in enumerate(source.strip().splitlines()):
        line = line.strip()

        parts = line.split()

        nodeId = parts[0]

        addReverseIndex(reverseIndex, nodeId, index)

        if "is at" in line:
            definitions[index] = {
                "baseNode": nodeId,
                "type": "at",
            }
            setResolvedNode(
                reverseIndex,
                nodeId,
                int(parts[3].split(",")[0]),
                int(parts[3].split(",")[1]),
            )
        elif "is between" in line:
            depNode1 = parts[3]
            depNode2 = parts[5]
            definitions[index] = {
                "baseNode": nodeId,
                "type": "between",
                "node1": depNode1,
                "node2": depNode2,
            }
            addReverseIndex(reverseIndex, depNode1, index, isInput=True)
            addReverseIndex(reverseIndex, depNode2, index, isInput=True)

        elif "is +" in line or "is -" in line:
            node = parts[4]
            definitions[index] = {
                "baseNode": nodeId,
                "type": "from",
                "node": parts[4],
                "dx": int(parts[2].split(",")[0]),
                "dy": int(parts[2].split(",")[1]),
            }
            addReverseIndex(reverseIndex, node, index, isInput=True)
    return definitions, reverseIndex


def addReverseIndex(
    reverseIndex: dict[str, ReverseIndex],
    nodeId: str,
    index: int,
    isInput: bool = False,
):
    if nodeId not in reverseIndex:
        reverseIndex[nodeId] = {"input": [], "output": []}
    if isInput:
        reverseIndex[nodeId]["input"].append(index)
    else:
        reverseIndex[nodeId]["output"].append(index)


def setResolvedNode(reverseIndex: dict[str, ReverseIndex], nodeId: str, x: int, y: int):
    if nodeId not in reverseIndex:
        raise NodeError(f"Node {nodeId} not found in reverse index")
    if reverseIndex[nodeId].get("x") is not None or reverseIndex[nodeId].get("y") is not None:
        raise NodeError(f"Node {nodeId} already has resolved coordinates")
    reverseIndex[nodeId]["x"] = x
    reverseIndex[nodeId]["y"] = y


def createEquations(
    definitions: dict[int, NodeDefinition], reverseIndex: dict[str, ReverseIndex]
) -> dict[int, Equation]:
    equations: dict[int, Equation] = {}
    for index, definition in definitions.items():
        nodeId = definition["baseNode"]
        equation: Equation = {
            "coefs": {},
            "constant": {"x": Fraction(0), "y": Fraction(0)},
        }
        if definition["type"] == "between":
            equation["coefs"] = {
                nodeId: Fraction(2),
                definition["node1"]: Fraction(-1),
                definition["node2"]: Fraction(-1),
            }
        elif definition["type"] == "from":
            equation["coefs"] = {
                nodeId: Fraction(1),
                definition["node"]: Fraction(-1),
            }
            equation["constant"] = {
                "x": Fraction(definition["dx"]),
                "y": Fraction(definition["dy"]),
            }
        else:
            continue  # Skip 'at' definitions as they are already resolved

        for depNodeId in list(equation["coefs"]):
            depNode = reverseIndex[depNodeId]
            if "x" in depNode and "y" in depNode:
                coef = equation["coefs"].pop(depNodeId)
                equation["constant"]["x"] -= coef * depNode["x"]
                equation["constant"]["y"] -= coef * depNode["y"]

        if len(equation["coefs"]) > 0:
            equations[index] = equation

        elif equation["constant"] != {"x": Fraction(0), "y": Fraction(0)}:
            raise DefinitionError(
                f"Equation for node {nodeId} has no unresolved dependencies but non-zero constant"
            )

    return equations


def solveEquations(equations: dict[int, Equation]) -> dict[str, NodePosition]:
    pivot: dict[str, int] = {}
    positions: dict[str, NodePosition] = {}
    for index, equation in equations.items():
        if len(equation["coefs"]) == 0:
            if equation["constant"] != {"x": Fraction(0), "y": Fraction(0)}:
                raise DefinitionError(
                    f"Equation at index {index} has no unresolved dependencies but non-zero constant"
                )
            continue  # Skip equations with no unresolved dependencies
        pivotName = next(iter(equation["coefs"].keys()))
        pivot[pivotName] = index
        divider = equation["coefs"][pivotName]
        divideEquation(equation, divider)
        for other in [
            e for i, e in equations.items() if i != index and pivotName in e["coefs"]
        ]:
            factor = other["coefs"][pivotName]
            for key, coef in equation["coefs"].items():
                other["coefs"][key] = (
                    other["coefs"].get(key, Fraction(0)) - factor * coef
                )
                if other["coefs"][key] == 0:
                    del other["coefs"][key]
            other["constant"]["x"] -= factor * equation["constant"]["x"]
            other["constant"]["y"] -= factor * equation["constant"]["y"]

    for nodeId, index in pivot.items():
        e = equations[index]
        if len(e["coefs"]) == 1:
            positions[nodeId] = {
                "x": e["constant"]["x"],
                "y": e["constant"]["y"],
            }
    return positions


def divideEquation(equation: Equation, value: Fraction):
    if value == 0:
        raise ValueError("Cannot divide equation by zero")
    for key in equation["coefs"]:
        equation["coefs"][key] /= value
    equation["constant"]["x"] /= value
    equation["constant"]["y"] /= value


def main():
    if args.test:
        source = testinput
    else:
        with open("input.txt") as f:
            source = f.read()
    definitions, reverseIndex = createDefinitions(source)
    equations = createEquations(definitions, reverseIndex)
    positions = solveEquations(equations)
    node = args.node
    print(f"{int(positions[node]['x'])},{int(positions[node]['y'])}")


if __name__ == "__main__":
    sys.exit(main())
