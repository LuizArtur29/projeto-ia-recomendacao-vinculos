from gerar_dataset import NECESSIDADE_ESPECIALIDADES


def calcular_score_regra(paciente, profissional):
    """Calcula um score de compatibilidade entre 0 e 100."""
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

    score += min(int(profissional["anos_experiencia"]), 10)

    if paciente["nivel_suporte"] == "alto" and int(profissional["aceita_alta_complexidade"]) == 1:
        score += 10
    elif paciente["nivel_suporte"] == "alto" and int(profissional["aceita_alta_complexidade"]) == 0:
        score -= 15

    if int(paciente["frequencia_semanal"]) >= 3 and ocupacao > 0.70:
        score -= 10

    return max(0, min(score, 100))
