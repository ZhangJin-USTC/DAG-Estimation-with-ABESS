"""DEA: DAG Estimation with ABESS.

This package exposes the implementation used in the accompanying paper:
DEA for node-by-node topological ordering search, DEAL for layer-by-layer
acceleration, and DEAP for incorporating prior knowledge.
"""

from .abessdag import abessdag
from .utils import (
    batchimport,
    edge_stat,
    edge_summary,
    graphgen,
    iscompatible,
    mostcauses,
    pps,
    simdag,
    simdag_nonequalvar,
)

__all__ = [
    "abessdag",
    "batchimport",
    "edge_stat",
    "edge_summary",
    "graphgen",
    "iscompatible",
    "mostcauses",
    "pps",
    "simdag",
    "simdag_nonequalvar",
]
