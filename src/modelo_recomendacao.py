from pathlib import Path
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from regras import calcular_score_regra

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def carregar_base():
    pacientes = pd.read_csv(DATA_DIR / "pacientes.csv")
    profissionais = pd.read_csv(DATA_DIR / "profissionais.csv")
    vinculos = pd.read_csv(DATA_DIR / "vinculos.csv")

    base = vinculos.merge(pacientes, on="id_paciente").merge(profissionais, on="id_profissional")
    base["ocupacao_profissional"] = base["carga_atual"] / base["max_atendimentos"]

    scores = []
    for _, linha in base.iterrows():
        paciente = linha[[
            "necessidade_principal", "nivel_suporte", "turno_preferencial", "frequencia_semanal"
        ]]
        profissional = linha[[
            "especialidade", "turno_disponivel", "carga_atual", "max_atendimentos",
            "anos_experiencia", "aceita_alta_complexidade"
        ]]
        scores.append(calcular_score_regra(paciente, profissional))
    base["score_regra"] = scores
    base["pred_regra"] = (base["score_regra"] >= 60).astype(int)
    return base


def montar_pipeline(modelo):
    colunas_categoricas = [
        "necessidade_principal", "nivel_suporte", "turno_preferencial", "comorbidade",
        "especialidade", "turno_disponivel"
    ]
    colunas_numericas = [
        "idade", "frequencia_semanal", "anos_experiencia", "carga_atual",
        "max_atendimentos", "aceita_alta_complexidade", "ocupacao_profissional", "score_regra"
    ]

    preprocessador = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), colunas_categoricas),
            ("num", StandardScaler(), colunas_numericas),
        ]
    )

    return Pipeline(steps=[("preprocessador", preprocessador), ("modelo", modelo)])


def avaliar(y_true, y_pred):
    return {
        "acuracia": accuracy_score(y_true, y_pred),
        "precisao": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1_score": f1_score(y_true, y_pred, zero_division=0),
    }


def treinar_e_avaliar():
    base = carregar_base()
    y = base["vinculo_adequado"]
    X = base.drop(columns=["vinculo_adequado"])

    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    resultados = []

    # Baseline: regras manuais.
    metricas_regras = avaliar(y_teste, X_teste["pred_regra"])
    resultados.append({"metodo": "Pontuacao por regras", **metricas_regras})

    modelos = {
        "Regressao Logistica": LogisticRegression(max_iter=1000, class_weight="balanced", random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=200, max_depth=8, class_weight="balanced", random_state=42),
    }

    modelos_treinados = {}
    for nome, estimador in modelos.items():
        pipeline = montar_pipeline(estimador)
        pipeline.fit(X_treino, y_treino)
        pred = pipeline.predict(X_teste)
        resultados.append({"metodo": nome, **avaliar(y_teste, pred)})
        modelos_treinados[nome] = pipeline

        matriz = confusion_matrix(y_teste, pred)
        pd.DataFrame(
            matriz,
            index=["real_0", "real_1"],
            columns=["pred_0", "pred_1"]
        ).to_csv(RESULTS_DIR / f"matriz_confusao_{nome.lower().replace(' ', '_')}.csv")

    df_resultados = pd.DataFrame(resultados)
    df_resultados.to_csv(RESULTS_DIR / "metricas.csv", index=False)

    return base, df_resultados, modelos_treinados["Random Forest"]


if __name__ == "__main__":
    _, metricas, _ = treinar_e_avaliar()
    print(metricas.round(3).to_string(index=False))
