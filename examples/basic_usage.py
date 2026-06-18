"""Basic example for DEA, DEAL, and DEAP.

Run from the repository root with:

    python examples/basic_usage.py
"""

from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from dea import abessdag, graphgen, simdag


def main():
    graph = graphgen(p=8, q=2, min_w=0.5, max_w=1.0, graph_type="ER")
    data = simdag(n=300, graph=graph, sd=1.0, error_type="Gaussian")

    order_dea, edges_dea = abessdag(data)
    print("DEA topological ordering:")
    print(order_dea)
    print("\nDEA estimated edges:")
    print(edges_dea)

    order_deal, edges_deal = abessdag(data, nu=0.1)
    print("\nDEAL layer-by-layer ordering:")
    print(order_deal)
    print("\nDEAL estimated edges:")
    print(edges_deal)

    strong_knowledge = pd.DataFrame(
        {"Cause": ["X0", "X3"], "Effect": ["X2", "X6"]}
    )
    weak_knowledge = pd.DataFrame(
        {
            "Cause": ["X5", "X6", "X7", "X0", "X1", "X5"],
            "Effect": ["X0", "X1", "X2", "X6", "X0", "X4"],
        }
    )
    order_deap, edges_deap = abessdag(
        data, kset=strong_knowledge, wkset=weak_knowledge
    )
    print("\nDEAP ordering with prior knowledge:")
    print(order_deap)
    print("\nDEAP estimated edges:")
    print(edges_deap)


if __name__ == "__main__":
    main()
