from pathlib import Path
import pandas as pd

from modelo_recomendacao import treinar_e_avaliar, RESULTS_DIR

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"


def gerar_recomendacoes(top_k=3):
    base, _, modelo = treinar_e_avaliar()
    probabilidades = modelo.predict_proba(base.drop(columns=["vinculo_adequado"]))[:, 1]
    base = base.copy()
    base["probabilidade_ml"] = probabilidades

    recomendacoes = []
    for id_paciente, grupo in base.groupby("id_paciente"):
        melhores = grupo.sort_values("probabilidade_ml", ascending=False).head(top_k)
        for posicao, (_, linha) in enumerate(melhores.iterrows(), start=1):
            justificativas = []
            if linha["score_regra"] >= 60:
                justificativas.append("boa compatibilidade geral")
            if linha["turno_preferencial"] == linha["turno_disponivel"]:
                justificativas.append("turno compatível")
            if linha["ocupacao_profissional"] <= 0.75:
                justificativas.append("carga disponível")
            if linha["anos_experiencia"] >= 5:
                justificativas.append("experiência relevante")
            if not justificativas:
                justificativas.append("similaridade com vínculos do conjunto de treinamento")

            recomendacoes.append({
                "id_paciente": int(linha["id_paciente"]),
                "paciente": linha["nome_ficticio_x"],
                "necessidade_principal": linha["necessidade_principal"],
                "posicao": posicao,
                "id_profissional": int(linha["id_profissional"]),
                "profissional": linha["nome_ficticio_y"],
                "especialidade": linha["especialidade"],
                "score_regra": int(linha["score_regra"]),
                "probabilidade_ml": round(float(linha["probabilidade_ml"]), 3),
                "justificativa": "; ".join(justificativas),
            })

    df = pd.DataFrame(recomendacoes)
    df.to_csv(RESULTS_DIR / "recomendacoes.csv", index=False)
    return df


if __name__ == "__main__":
    recomendacoes = gerar_recomendacoes()
    print(recomendacoes.head(15).to_string(index=False))
