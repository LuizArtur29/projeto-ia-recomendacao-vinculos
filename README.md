# Recomendação Inteligente de Vínculos entre Pacientes e Profissionais

Projeto final da disciplina de Inteligência Artificial.

## Problema

O sistema assistencial possui dados de pacientes e profissionais, mas pode não possuir uma tabela clara de vínculo entre eles. Sem esse vínculo, uma solução simples seria permitir que todos os profissionais visualizassem todos os pacientes. Este projeto propõe uma alternativa: recomendar automaticamente quais profissionais são mais adequados para acompanhar cada paciente.

## Objetivo

Criar um sistema de recomendação que ranqueia profissionais para cada paciente com base em:

- necessidade principal do paciente;
- especialidade do profissional;
- turno preferencial/disponível;
- carga atual de atendimentos;
- experiência profissional;
- nível de suporte do paciente.

## Técnicas de IA usadas

- Sistema de recomendação por ranqueamento;
- Pontuação por regras como baseline;
- Aprendizagem de Máquina supervisionada;
- Regressão Logística;
- Random Forest.

## Estrutura

```text
projeto-ia-recomendacao-vinculos/
├── artigo/
│   └── artigo_recomendacao_vinculos_sbc.docx
├── data/
│   ├── pacientes.csv
│   ├── profissionais.csv
│   └── vinculos.csv
├── results/
│   ├── metricas.csv
│   ├── recomendacoes.csv
│   ├── comparacao_metricas.png
│   ├── matriz_confusao_random_forest.csv
│   └── matriz_confusao_regressao_logistica.csv
├── src/
│   ├── gerar_dataset.py
│   ├── regras.py
│   ├── modelo_recomendacao.py
│   ├── recomendar.py
│   ├── graficos.py
│   └── main.py
├── requirements.txt
└── roteiro_apresentacao.md
```

## Como executar

Crie e ative um ambiente virtual, se desejar:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o projeto completo:

```bash
python src/main.py
python src/graficos.py
```

## Resultados obtidos

| Método | Acurácia | Precisão | Recall | F1-score |
|---|---:|---:|---:|---:|
| Pontuação por regras | 0.911 | 0.600 | 0.931 | 0.730 |
| Regressão Logística | 0.938 | 0.674 | 1.000 | 0.806 |
| Random Forest | 0.978 | 0.853 | 1.000 | 0.921 |

O modelo Random Forest foi o melhor método na simulação, com F1-score de 0.921.

## Observação importante

Os dados são sintéticos e fictícios. O projeto não usa dados reais de pacientes ou profissionais. Em um cenário real, a recomendação deve ser validada por uma equipe humana responsável.
