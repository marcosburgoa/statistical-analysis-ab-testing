"""Executa o projeto de ponta a ponta: notebooks (que geram reports/data/*.json) e relatório HTML.

Uso:  python main.py
Tudo é simulado com semente fixa; o resultado é o mesmo a cada execução.
"""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
NOTEBOOKS = ["00_planejamento", "01_experimento_e_saude", "02_analise_resultados", "03_validacao_simulacao"]


def main() -> None:
    for nb in NOTEBOOKS:
        print(f"Executando {nb} ...")
        subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute", "--inplace",
                        "--ExecutePreprocessor.timeout=900", str(RAIZ / "notebooks" / f"{nb}.ipynb")],
                       check=True, cwd=RAIZ / "notebooks")
    print("Gerando relatório ...")
    subprocess.run([sys.executable, "-m", "src.gerar_relatorio"], check=True, cwd=RAIZ)
    print("Pronto: reports/relatorio.html")


if __name__ == "__main__":
    main()
