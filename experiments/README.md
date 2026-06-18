# Experiments

This directory contains scripts and summarized results used for the numerical
experiments in the paper.

- `simulation/`: main simulation scripts and summarized result tables.
- `supplementary/`: supplementary experiments, including layer-by-layer
  sensitivity checks and non-Gaussian noise experiments.

Some scripts in this directory keep local copies of the original implementation
files for reproducibility of the submitted experiments. For new analyses, use
the cleaned core implementation in `src/dea/`.

Large generated simulation datasets are not included in this repository. See
the README files inside the corresponding `data/` folders for download or
generation notes.
