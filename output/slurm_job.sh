#!/bin/bash
#SBATCH --job-name=docking_job
#SBATCH --output=slurm_output.txt
#SBATCH --ntasks=1
#SBATCH --gres=gpu:1
#SBATCH --time=00:10:00

python src/main.py
