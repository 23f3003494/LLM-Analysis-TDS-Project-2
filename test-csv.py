# tools.py (or exec_tools.py)
import sys
import subprocess
import io
from contextlib import redirect_stdout
from typing import List, Dict

import pkg_resources  # comes with setuptools


def get_installed_packages() -> dict:
    """
    Return currently installed packages as {name: version}.
    """
    pkgs = {dist.project_name: dist.version for dist in pkg_resources.working_set}
    return {"packages": pkgs}
    
    
    
def pip_install_packages(packages: List[str]) -> dict:
    """
    Install one or more packages into the *current env* using pip.
    Returns a status and simplified log.

    Example input: ["pandas", "numpy==1.26.4"]
    """
    if not packages:
        return {"status": "no_packages", "log": "No packages requested."}

    # Build command: python -m pip install ...
    cmd = [sys.executable, "-m", "pip", "install"] + list(packages)

    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=600,  # 10 minutes max
        )
        ok = proc.returncode == 0
        log = (proc.stdout or "") + "\n" + (proc.stderr or "")
        # Truncate huge logs
        log = log[-4000:]
        return {
            "status": "ok" if ok else "error",
            "returncode": proc.returncode,
            "log": log,
        }
    except Exception as e:
        return {
            "status": "exception",
            "error": str(e),
        }
