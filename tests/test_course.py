"""Runs every project solution and every notebook. Use: pytest"""
import subprocess
import sys
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = sorted(ROOT.glob("*-project-*"))
NOTEBOOKS = sorted(ROOT.glob("[0-9]*/*.ipynb"))


def run(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)


def test_setup_check():
    result = run(ROOT / "02-setup" / "check_setup.py")
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("project", PROJECTS, ids=lambda p: p.name)
def test_solution_passes(project):
    result = run(project / "check.py", "solution")
    assert result.returncode == 0, result.stdout + result.stderr
    assert run(project / "solution.py").returncode == 0


@pytest.mark.parametrize("notebook", NOTEBOOKS, ids=lambda p: f"{p.parent.name}/{p.name}")
def test_notebook_runs(notebook):
    content = nbformat.read(notebook, as_version=4)
    code = "\n".join(cell.source for cell in content.cells if cell.cell_type == "code")
    if "USE_REAL_COMPUTER = True" in code:
        pytest.skip("This notebook is switched to a real quantum computer")
    NotebookClient(content, timeout=180, kernel_name="python3").execute(cwd=str(notebook.parent))
