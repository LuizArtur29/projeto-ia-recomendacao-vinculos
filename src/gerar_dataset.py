import random
from pathlib import Path
import pandas as pd

SEED = 42
random.seed(SEED)

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

NECESSIDADE_ESPECIALIDADES = {
    "fala": ["Fonoaudiologia"],
    "motricidade": ["Fisioterapia", "Terapia Ocupacional"],
    "comportamental": ["Psicologia", "Pedagogia"],
    "aprendizagem": ["Pedagogia", "Psicologia"],
    "autonomia_vida_diaria": ["Terapia Ocupacional"],
    "social": ["Servico Social", "Psicologia"],
    "sensorial": ["Terapia Ocupacional", "Fonoaudiologia"],
    "nutricional": ["Nutricao"],
}

NOMES_PACIENTES = [
    "Ana Clara", "Joao Miguel", "Maria Eduarda", "Pedro Henrique", "Laura Beatriz",
    "Arthur Gabriel", "Helena Sofia", "Lucas Rafael", "Isabela Vitoria", "Davi Lucas",
    "Manuela Alice", "Miguel Angelo", "Julia Helena", "Bernardo Luiz", "Livia Maria",
    "Heitor Samuel", "Sophia Valentina", "Gustavo Henrique", "Cecilia Raquel", "Rafael Augusto",
    "Clara Eloisa", "Enzo Gabriel", "Mariana Luiza", "Felipe Eduardo", "Yasmin Gabriela",
    "Theo Benjamin", "Lorena Cristina", "Matheus Vinicius", "Bianca Eloah", "Caio Antonio",
    "Emanuelly Sara", "Gabriel Dantas", "Valentina Isis", "Nicolas Andre", "Leticia Fernanda",
    "Samuel Otavio", "Alice Manu", "Leonardo Caue", "Rebeca Mirella", "Henrique Bento",
    "Sofia Yasmin", "Murilo Levi", "Lara Vitoria", "Daniel Tomas", "Melissa Agatha",
    "Benicio Jose", "Maitê Helena", "Vicente Paulo", "Nicole Amanda", "Otavio Enrico",
    "Camila Yasmin", "Raul Vinicius", "Antonella Cecilia", "Igor Mateus", "Beatriz Nicole",
    "Ian Augusto", "Heloisa Lara", "Bryan Miguel", "Luiza Isabel", "Pietro Lucas"
]

NOMES_PROFISSIONAIS = [
    ("Mariana Alves", "Fonoaudiologia"),
    ("Roberto Lima", "Fisioterapia"),
    ("Juliana Costa", "Psicologia"),
    ("Patricia Rocha", "Pedagogia"),
    ("Renata Nunes", "Terapia Ocupacional"),
    ("Carlos Araujo", "Servico Social"),
    ("Fernanda Souza", "Fonoaudiologia"),
    ("Diego Martins", "Fisioterapia"),
    ("Camila Ferreira", "Psicologia"),
    ("Bruna Carvalho", "Nutricao"),
    ("Paulo Henrique", "Pedagogia"),
    ("Aline Barbosa", "Terapia Ocupacional"),
    ("Tatiane Moura", "Servico Social"),
    ("Marcelo Duarte", "Psicologia"),
    ("Carolina Dias", "Fonoaudiologia"),
]

TURNOS = ["manha", "tarde"]
NIVEIS_SUPORTE = ["baixo", "medio", "alto"]
COMORBIDADES = ["nenhuma", "TEA", "deficiencia_intelectual", "paralisia_cerebral", "TDAH", "sindrome_down"]

def gerar_pacientes(n=60):
    pacientes = []
    necessidades = list(NECESSIDADE_ESPECIALIDADES.keys())
    for i in range(1, n + 1):
        necessidade = random.choice(necessidades)
        nivel = random.choices(NIVEIS_SUPORTE, weights=[0.25, 0.45, 0.30])[0]
        idade = random.randint(4, 18)
        frequencia = random.choice([1, 1, 2, 2, 3])
        pacientes.append({
            "id_paciente": i,
            "nome_ficticio": NOMES_PACIENTES[i - 1],
            "idade": idade,
            "necessidade_principal": necessidade,
            "nivel_suporte": nivel,
            "turno_preferencial": random.choice(TURNOS),
            "frequencia_semanal": frequencia,
            "comorbidade": random.choice(COMORBIDADES),
        })
    return pd.DataFrame(pacientes)

def gerar_profissionais():
    profissionais = []
    for i, (nome, especialidade) in enumerate(NOMES_PROFISSIONAIS, start=1):
        max_atend = random.randint(10, 18)
        carga = random.randint(2, max_atend - 2)
        profissionais.append({
            "id_profissional": i,
            "nome_ficticio": nome,
            "especialidade": especialidade,
            "anos_experiencia": random.randint(1, 12),
            "turno_disponivel": random.choice(TURNOS),
            "carga_atual": carga,
            "max_atendimentos": max_atend,
            "aceita_alta_complexidade": random.choice([0, 1, 1]),
        })
    return pd.DataFrame(profissionais)

def score_compatibilidade(paciente, profissional):
    score = 0
    especialidades_adequadas = NECESSIDADE_ESPECIALIDADES[paciente["necessidade_principal"]]

    if profissional["especialidade"] in especialidades_adequadas:
        score += 50
    elif profissional["especialidade"] in ["Psicologia", "Terapia Ocupacional", "Pedagogia"]:
        score += 15

    if paciente["turno_preferencial"] == profissional["turno_disponivel"]:
        score += 15

    ocupacao = profissional["carga_atual"] / profissional["max_atendimentos"]
    if ocupacao <= 0.50:
        score += 15
    elif ocupacao <= 0.75:
        score += 8
    else:
        score -= 10

    score += min(profissional["anos_experiencia"], 10)

    if paciente["nivel_suporte"] == "alto" and profissional["aceita_alta_complexidade"] == 1:
        score += 10
    elif paciente["nivel_suporte"] == "alto" and profissional["aceita_alta_complexidade"] == 0:
        score -= 15

    if paciente["frequencia_semanal"] >= 3 and ocupacao > 0.70:
        score -= 10

    # Pequena variação para simular fatores humanos que não estão no banco.
    score += random.randint(-5, 5)
    return max(0, min(score, 100))

def gerar_vinculos(pacientes, profissionais):
    linhas = []
    for _, paciente in pacientes.iterrows():
        scores_paciente = []
        for _, profissional in profissionais.iterrows():
            score = score_compatibilidade(paciente, profissional)
            scores_paciente.append((profissional["id_profissional"], score))
        melhores = sorted(scores_paciente, key=lambda item: item[1], reverse=True)[:2]
        ids_melhores = {item[0] for item in melhores}
        for id_profissional, score in scores_paciente:
            linhas.append({
                "id_paciente": int(paciente["id_paciente"]),
                "id_profissional": int(id_profissional),
                "score_referencia": int(score),
                "vinculo_adequado": 1 if id_profissional in ids_melhores and score >= 50 else 0,
            })
    return pd.DataFrame(linhas)

def main():
    pacientes = gerar_pacientes()
    profissionais = gerar_profissionais()
    vinculos = gerar_vinculos(pacientes, profissionais)

    pacientes.to_csv(DATA_DIR / "pacientes.csv", index=False)
    profissionais.to_csv(DATA_DIR / "profissionais.csv", index=False)
    vinculos.to_csv(DATA_DIR / "vinculos.csv", index=False)

    print("Arquivos gerados em data/:")
    print("- pacientes.csv")
    print("- profissionais.csv")
    print("- vinculos.csv")
    print(f"Total de combinações paciente-profissional: {len(vinculos)}")
    print(f"Total de vínculos positivos: {vinculos['vinculo_adequado'].sum()}")

if __name__ == "__main__":
    main()
