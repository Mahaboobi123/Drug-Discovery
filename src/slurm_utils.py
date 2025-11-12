import subprocess
import os

def submit_slurm_job(script_path, job_name="dock_job", nodes=1, gpus=1, ntasks=1):
    cmd = [
        "sbatch",
        f"--job-name={job_name}",
        f"--nodes={nodes}",
        f"--gpus={gpus}",
        f"--ntasks={ntasks}",
        script_path
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(result.stderr)
    return result
