"""Tests for the equation-based solver (pytest).

Adjust the import below to match your module name.
If createDefinitions expects a list of lines rather than a string,
only the `solve` helper needs to change.
"""

from fractions import Fraction
from textwrap import dedent

import pytest
from part2 import (  # adjust the module name
    DefinitionError,
    NodePosition,
    createDefinitions,
    createEquations,
    solveEquations,
)

# --- helpers

def source(text: str) -> str:
    return dedent(text).strip()


def solve(text: str):
    definitions, reverseIndex = createDefinitions(source(text))
    equations = createEquations(definitions, reverseIndex)
    return solveEquations(equations)


def xy(position: NodePosition) -> tuple[Fraction, Fraction]:
    return (position["x"], position["y"])


# --- full example

def test_exemple_complet():
    """The puzzle example: direct from, inverse from, between, arbitrary order."""
    positions = solve("""
        A is at 10606,13707
        B is +17,-161 from A
        C is -91,+60 from D
        E is at 10379,13888
        G is +0,-0 from H
        SHOVEL is between F and C
        F is at 9960,13817
        D is between E and B
    """)
    assert xy(positions["B"]) == (10623, 13546)
    assert xy(positions["D"]) == (10501, 13717)
    assert xy(positions["C"]) == (10410, 13777)
    assert xy(positions["SHOVEL"]) == (10185, 13797)


def test_exemple_noeuds_indetermines():
    """G and H are only linked to each other: no position can be determined."""
    positions = solve("""
        A is at 10606,13707
        G is +0,-0 from H
    """)
    assert "G" not in positions
    assert "H" not in positions


# --- from


def test_from_direct():
    """B = A + (dx, dy)."""
    positions = solve("""
        A is at 10,20
        B is +5,-3 from A
    """)
    assert xy(positions["B"]) == (15, 17)


def test_from_inverse():
    """Q known, P unknown: P = Q − (dx, dy)."""
    positions = solve("""
        Q is at 10,20
        Q is +5,-3 from P
    """)
    assert xy(positions["P"]) == (5, 23)


def test_from_chaine_avant_definition():
    """A line may reference a node defined further down."""
    positions = solve("""
        C is +1,+1 from B
        B is +1,+1 from A
        A is at 0,0
    """)
    assert xy(positions["C"]) == (2, 2)


# --- between


def test_between_direct():
    """M = midpoint(N1, N2)."""
    positions = solve("""
        N1 is at 0,0
        N2 is at 10,20
        M is between N1 and N2
    """)
    assert xy(positions["M"]) == (5, 10)


def test_between_inverse():
    """M and N1 known: N2 = 2·M − N1."""
    positions = solve("""
        M is at 5,10
        N1 is at 0,0
        M is between N1 and N2
    """)
    assert xy(positions["N2"]) == (10, 20)


def test_between_resultat_fractionnaire():
    """The midpoint may land on a half: the computation must stay exact."""
    positions = solve("""
        N1 is at 0,0
        N2 is at 1,3
        M is between N1 and N2
    """)
    assert xy(positions["M"]) == (Fraction(1, 2), Fraction(3, 2))


# --- cases that require Gauss


def test_cycle_deux_inconnues():
    """No definition has a single unknown; only combining them solves it.

    2B = A + C  et  2D = B + C, avec A = (0,0), D = (6,6)
    → B = (4,4), C = (8,8)
    """
    positions = solve("""
        A is at 0,0
        D is at 6,6
        B is between A and C
        D is between B and C
    """)
    assert xy(positions["B"]) == (4, 4)
    assert xy(positions["C"]) == (8, 8)


def test_cycle_mixte_from_et_between():
    """Like the real problem: X is only linked to the rest through a `from`,
    and the rest is a cycle of `between`.

    A = (0,0), D = (6,6), B = mid(A, C), D = mid(B, C) → B = (4,4)
    K is +1,+1 from B, then K is +10,+10 from X → X = (−5,−5)
    """
    positions = solve("""
        K is +10,+10 from X
        A is at 0,0
        B is between A and C
        K is +1,+1 from B
        D is between B and C
        D is at 6,6
    """)
    assert xy(positions["X"]) == (-5, -5)


# --- createEquations alone


def test_equations_sans_substitution():
    definitions, reverseIndex = createDefinitions(
        source("""
        B is +5,-3 from A
        M is between N1 and N2
    """)
    )
    equations = list(createEquations(definitions, reverseIndex).values())

    assert {"coefs": {"B": 1, "A": -1}, "constant": {"x": 5, "y": -3}} in equations
    assert {
        "coefs": {"M": 2, "N1": -1, "N2": -1},
        "constant": {"x": 0, "y": 0},
    } in equations


def test_equations_avec_substitution():
    """A is known: it leaves the equation and its value moves into the constant."""
    definitions, reverseIndex = createDefinitions(
        source("""
        A is at 10,20
        B is +5,-3 from A
    """)
    )
    equations = list(createEquations(definitions, reverseIndex).values())

    assert equations == [{"coefs": {"B": 1}, "constant": {"x": 15, "y": 17}}]


def test_equations_constante_ignoree():
    """`at` definitions produce no equation."""
    definitions, reverseIndex = createDefinitions(
        source("""
        A is at 10,20
    """)
    )
    assert createEquations(definitions, reverseIndex) == {}


def test_equation_entierement_connue_et_coherente():
    """All nodes known and consistent: the equation is simply dropped."""
    definitions, reverseIndex = createDefinitions(
        source("""
        A is at 10,20
        B is at 15,17
        B is +5,-3 from A
    """)
    )
    assert createEquations(definitions, reverseIndex) == {}


def test_equation_entierement_connue_et_incoherente():
    """All nodes known but contradictory: error."""
    definitions, reverseIndex = createDefinitions(
        source("""
        A is at 10,20
        B is at 99,99
        B is +5,-3 from A
    """)
    )
    with pytest.raises(DefinitionError):
        createEquations(definitions, reverseIndex)