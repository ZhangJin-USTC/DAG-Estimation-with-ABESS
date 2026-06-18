# DEA: DAG Estimation with ABESS

This repository contains the code and data used for the paper

> **Estimating Directed Acyclic Graphs via Topological Ordering Search and Prior Knowledge**

DEA (**D**AG **E**stimation with **A**BESS) estimates directed acyclic graphs
(DAGs) from observational data by combining topological ordering search with
adaptive best-subset selection (ABESS). The repository also includes two
extensions:

- **DEAL**: a layer-by-layer version of DEA for faster topological ordering
  search when several nodes can be selected in the same layer.
- **DEAP**: a prior-knowledge extension that can incorporate strong and weak
  ordering information through candidate-set restrictions.

The code is provided as a research implementation for reproducing the paper's
experiments and for illustrating the proposed algorithms.

## Repository Structure

```text
.
|-- src/dea/                  # Core Python implementation
|   |-- abessdag.py           # Main DEA/DEAL/DEAP function
|   `-- utils.py              # Data generation and evaluation utilities
|-- examples/                 # Minimal runnable examples
|-- experiments/
|   |-- simulation/           # Simulation scripts and summarized results
|   `-- supplementary/        # Supplementary experiments
|-- data/real/                # Real-data examples used in the paper
|   |-- marks/
|   |-- sachs/
|   `-- covid19/
|-- archive/old_versions/     # Earlier code kept for reference
|-- requirements.txt
|-- CITATION.cff
`-- LICENSE
```

## Installation

Create a Python environment and install the required packages:

```bash
pip install -r requirements.txt
```

The main dependency is [`abess`](https://abess.readthedocs.io/), together with
standard scientific Python packages.

Alternatively, install the repository in editable mode:

```bash
pip install -e .
```

For running the R baselines and parts of the simulation scripts, additional R
packages are required, including `pcalg`, `EqVarDAG`, `bnlearn`, `np`, `mgcv`,
`igraph`, and `ggplot2`. These are only needed for reproducing the full
benchmark comparisons, not for running DEA itself.

## Quick Start

Run the minimal example from the repository root:

```bash
python examples/basic_usage.py
```

The same workflow can be written directly as:

```python
from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path("src").resolve()))

from dea import abessdag, graphgen, simdag

graph = graphgen(p=8, q=2, min_w=0.5, max_w=1.0, graph_type="ER")
data = simdag(n=300, graph=graph, sd=1.0, error_type="Gaussian")

# DEA: node-by-node topological ordering search
order_dea, edges_dea = abessdag(data)

# DEAL: layer-by-layer search; nu is the empirical threshold parameter
order_deal, edges_deal = abessdag(data, nu=0.1)

# DEAP: incorporate strong and weak prior knowledge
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
```

The main function returns

```text
(estimated_ordering, estimated_edges)
```

where `estimated_edges` is a `pandas.DataFrame` with columns `From` and `To`.

## Main Function

```python
abessdag(data_in, nu=0, kset=None, wkset=None)
```

Arguments:

- `data_in`: a `pandas.DataFrame` with variables in columns and observations in
  rows.
- `nu`: threshold used by DEAL. Setting `nu=0` gives the node-by-node DEA
  procedure. A positive value enables layer-by-layer selection.
- `kset`: strong prior knowledge set with columns `Cause` and `Effect`.
- `wkset`: weak prior knowledge set with columns `Cause` and `Effect`.

For historical compatibility, empty `pandas.DataFrame` objects are used as the
default knowledge sets in the original implementation.

## Experiments and Data

The `experiments/` directory contains scripts and summarized results for the
simulation studies and supplementary experiments. Some simulation scripts expect
large generated data files that are not included in the repository; see the
README files inside the corresponding `data/` folders for details.

The `data/real/` directory contains the real-data examples used in the paper:

- the marks dataset,
- the Sachs protein-signaling dataset, and
- COVID-19 data derived from the Johns Hopkins CSSE repository.

The real-data folders include the scripts used for the corresponding analyses.

## Citation

If you use this repository, please cite the accompanying paper:

```bibtex
@article{zhang2026dea,
  title   = {Estimating Directed Acyclic Graphs via Topological Ordering Search and Prior Knowledge},
  author  = {Zhang, Jin and Wang, Xueqin and Zhang, Hong and Zhu, Jin and Zhu, Junxian},
  journal = {Computational Statistics and Data Analysis},
  year    = {2026}
}
```

Please update the bibliographic information when the final publication details
become available.

## Notes

- The directory `archive/old_versions/` is kept only for historical reference.
  New users should use `src/dea/`.
- The code in this repository is a research implementation. For serious
  empirical work, it is recommended to check sensitivity to the DEAL threshold
  and to verify that any prior knowledge supplied to DEAP is appropriate for the
  application.
