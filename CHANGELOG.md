# Changelog

## Repository cleanup for GitHub release

- Reorganized the repository into `src/`, `examples/`, `experiments/`, `data/`,
  and `archive/`.
- Moved the cleaned core implementation to `src/dea/`.
- Added `examples/basic_usage.py` for a minimal DEA/DEAL/DEAP workflow.
- Rewrote `README.md` with installation, quick-start, directory, data, and
  citation instructions.
- Added `requirements.txt`, `pyproject.toml`, `CITATION.cff`, `LICENSE`, and
  `.gitignore`.
- Removed generated cache and local session files such as `__pycache__`,
  `.pyc`, `.RData`, and `.Rhistory`.
- Kept older implementation files in `archive/old_versions/` for reference.
