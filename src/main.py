import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
SRC_DIR = BASE_DIR / "src"


def rodar(script):
    print(f"\n=== Executando {script} ===")
    subprocess.run([sys.executable, str(SRC_DIR / script)], check=True)


if __name__ == "__main__":
    rodar("gerar_dataset.py")
    rodar("modelo_recomendacao.py")
    rodar("recomendar.py")
    print("\nProjeto executado com sucesso. Verifique as pastas data/ e results/.")
