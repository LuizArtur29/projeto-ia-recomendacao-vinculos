from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parents[1]
RESULTS_DIR = BASE_DIR / "results"


def main():
    metricas = pd.read_csv(RESULTS_DIR / "metricas.csv")
    metricas_plot = metricas.set_index("metodo")[["acuracia", "precisao", "recall", "f1_score"]]
    ax = metricas_plot.plot(kind="bar", figsize=(9, 5))
    ax.set_title("Comparação dos métodos de recomendação")
    ax.set_ylabel("Valor da métrica")
    ax.set_ylim(0, 1.05)
    ax.legend(title="Métrica", loc="lower right")
    plt.xticks(rotation=20, ha="right")
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "comparacao_metricas.png", dpi=160)
    print(f"Gráfico salvo em {RESULTS_DIR / 'comparacao_metricas.png'}")

if __name__ == "__main__":
    main()
