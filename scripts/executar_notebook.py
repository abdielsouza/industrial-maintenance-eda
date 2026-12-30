"""Executa o notebook de ponta a ponta, salva as saídas e valida o formato."""
from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / "notebooks/analise_exploratoria.ipynb"
nb = nbformat.read(path, as_version=4)
NotebookClient(nb, kernel_name="python3", timeout=180,
               resources={"metadata": {"path": str(ROOT)}}).execute()
nbformat.validate(nb)
nbformat.write(nb, path)
print(f"Notebook executado: {path.name}")
