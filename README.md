# HPC Molecular Docking Analysis Pipeline

This project provides a scalable, GPU-accelerated pipeline for analyzing molecular docking results using HPC clusters. It supports parallel processing, clustering, visualization, and interactive reporting.

## Project Structure
- `input/` : Place your .pdbqt docking result files here.
- `output/` : Optimized results, reports, and exports will be saved here.
- `src/` : Source code for the pipeline.
- `notebooks/` : Jupyter Notebooks for dashboard and analysis.
- `requirements.txt` : Python dependencies.
- `README.md` : Project overview and usage instructions.

## Main Features
- Parallel processing of docking data using SLURM and GPU acceleration
- Molecular structure manipulation and clustering (RDKit)
- Visualization and reporting (Matplotlib, Seaborn, Jupyter)
- Export options: .csv, .pdbqt, .pdf
- Performance monitoring and comparison

## Quick Start
1. Install dependencies: `pip install -r requirements.txt`
2. Place your docking result files in the `input/` folder.
3. Run the main pipeline: `python src/main.py`
4. Explore results in the `output/` folder or via the Jupyter dashboard in `notebooks/`.

See `README.md` for more details.