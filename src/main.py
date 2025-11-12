import os
import glob
from rdkit import Chem
from rdkit.Chem import AllChem
import pandas as pd

INPUT_DIR = 'input'
OUTPUT_DIR = 'output'

from docking_pipeline import (
    read_pdbqt_files,
    cluster_molecules,
    optimize_molecules,
    save_results
)
from visualization import plot_energy_distribution, plot_clustering
from export_utils import export_to_csv

import os
import time
from performance import monitor_performance
import subprocess
import logging
logging.basicConfig(filename=os.path.join(OUTPUT_DIR, 'pipeline.log'),
                    level=logging.INFO,
                    format='%(asctime)s %(levelname)s:%(message)s')


def main():
    try:
        # GPU acceleration demo (if cupy is available)
        try:
            import cupy as cp
            a = cp.arange(1000000)
            b = cp.arange(1000000)
            c = a + b
            logging.info("GPU acceleration (CuPy) demo completed.")
            print("GPU acceleration (CuPy) demo completed.")
        except ImportError:
            logging.warning("CuPy not installed. Skipping GPU acceleration demo.")
            print("CuPy not installed. Skipping GPU acceleration demo.")
        except Exception as e:
            logging.error(f"GPU acceleration error: {e}")
            print(f"GPU acceleration error: {e}")

        # SLURM job submission demo
        slurm_script = os.path.join(OUTPUT_DIR, 'slurm_job.sh')
        with open(slurm_script, 'w') as f:
            f.write("""#!/bin/bash\n#SBATCH --job-name=docking_job\n#SBATCH --output=slurm_output.txt\n#SBATCH --ntasks=1\n#SBATCH --gres=gpu:1\n#SBATCH --time=00:10:00\n\npython src/main.py\n""")
        logging.info(f"SLURM job script created at {slurm_script}.")
        print(f"SLURM job script created at {slurm_script}. To submit: sbatch {slurm_script}")

        start_time = time.time()
        molecules = read_pdbqt_files(INPUT_DIR)
        logging.info(f"Loaded {len(molecules)} molecules from {INPUT_DIR}")
        print(f"Loaded {len(molecules)} molecules from {INPUT_DIR}")
        if not molecules:
            logging.warning("No molecules found. Exiting.")
            print("No molecules found. Exiting.")
            return

        # Optimization
        optimized = optimize_molecules(molecules)
        logging.info(f"Optimized {len(optimized)} molecules.")
        print(f"Optimized {len(optimized)} molecules.")

        # Clustering (real, using fingerprints)
        clustered = cluster_molecules(optimized, n_clusters=3)
        n_clustered = sum([m.get('cluster') is not None for m in clustered])
        logging.info(f"Clustering complete. {n_clustered} molecules assigned to clusters.")
        print(f"Clustering complete. {n_clustered} molecules assigned to clusters.")

        # Prepare DataFrame for reporting
        df = pd.DataFrame([
            {
                'file': m['file'],
                'energy': m.get('energy', None),
                'cluster': m.get('cluster', None),
                'valid_mol': m['mol'] is not None
            }
            for m in clustered
        ])

        # Visualization
        if not df.empty:
            plot_energy_distribution(df)
            # Only plot clustering if there are valid cluster assignments
            if 'cluster' in df.columns and df['cluster'].notna().any():
                plot_clustering(df)

        # Export results
        export_to_csv(df, os.path.join(OUTPUT_DIR, 'summary.csv'))
        save_results(optimized, OUTPUT_DIR)

        end_time = time.time()
        runtime = monitor_performance(start_time, end_time)
        logging.info(f"Pipeline completed in {runtime:.2f} seconds.")
        print("\n==============================")
        print(f"Pipeline completed in {runtime:.2f} seconds.")
        print("==============================\n")
    except Exception as e:
        logging.error(f"Pipeline error: {e}")
        print(f"Pipeline error: {e}")

if __name__ == "__main__":
    main()
