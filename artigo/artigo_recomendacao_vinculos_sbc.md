# Recomendação Inteligente de Vínculos entre Pacientes e Profissionais em Sistemas de Atendimento Assistencial

Luiz Artur¹, Nome do Integrante 2¹, Nome do Integrante 3¹  
¹Instituto Federal da Paraíba campus Esperança (IFPB-ES)  
PB-121, s/n, Esperança – PB – Brazil  
{luiz.artur.coder, integrante2, integrante3}@academico.ifpb.edu.br

**Abstract.** This paper presents an AI approach to recommend links between patients and professionals in a multiprofessional care system. The proposal combines a rule-based score and supervised learning models to rank professionals according to patient needs, availability, workload and experience. Results with synthetic data indicate that Random Forest obtained the best F1-score.

**Resumo.** Este artigo apresenta uma abordagem de IA para recomendar vínculos entre pacientes e profissionais em um sistema de atendimento multiprofissional. A proposta combina pontuação por regras e aprendizagem supervisionada para ranquear profissionais conforme necessidade, disponibilidade, carga e experiência. Os resultados com dados sintéticos indicaram melhor F1-score para o Random Forest.

## Introdução

Instituições de atendimento assistencial e multiprofissional precisam organizar pacientes, profissionais e acompanhamentos conforme as demandas individuais de cada pessoa atendida. Em sistemas reais, porém, os dados podem vir de views ou bases externas que não informam explicitamente qual profissional acompanha cada paciente. Essa ausência dificulta o controle de acesso, a organização da rotina e a priorização dos atendimentos.

Uma solução imediata seria permitir que todos os profissionais visualizassem todos os pacientes. Embora simples, essa estratégia reduz o controle organizacional e pode aumentar a exposição desnecessária de dados. Este trabalho propõe uma alternativa baseada em inteligência artificial: recomendar vínculos entre pacientes e profissionais por meio de um ranking explicável, sem substituir a decisão da equipe responsável.

O objetivo é desenvolver e avaliar um sistema de recomendação capaz de sugerir profissionais adequados para cada paciente. Para isso, foram criados dados sintéticos, uma linha de base por regras e modelos de aprendizagem supervisionada, comparados por métricas de classificação.

## Fundamentação Teórica

Sistemas de recomendação são ferramentas que sugerem itens ou alternativas úteis a partir de informações sobre usuários, itens e contexto. No domínio da saúde, podem apoiar escolhas relacionadas a serviços, especialistas e encaminhamentos, desde que usados como suporte à decisão e não como substitutos do julgamento profissional.

Neste projeto, o paciente é descrito por atributos como idade, necessidade principal, nível de suporte, turno preferencial, frequência semanal e comorbidade. O profissional é descrito por especialidade, experiência, turno disponível, carga atual, capacidade máxima e disponibilidade para casos de maior complexidade. A recomendação é produzida a partir da compatibilidade entre esses atributos.

A aprendizagem supervisionada permite treinar modelos com exemplos rotulados. Cada combinação paciente-profissional foi representada como uma instância com o rótulo vínculo adequado ou não adequado. Foram testados Regressão Logística e Random Forest. A avaliação utilizou acurácia, precisão, revocação e F1-score.

## Trabalhos Relacionados

Ricci, Rokach e Shapira (2011) apresentam os fundamentos de sistemas de recomendação, base conceitual deste projeto. No contexto da saúde, Tran et al. (2021) revisam sistemas de recomendação aplicados a diferentes cenários de cuidado. Han et al. (2018) propõem um sistema híbrido para associação entre pacientes e médicos na atenção primária, tratando a escolha do profissional como problema de recomendação.

Este trabalho se diferencia por adaptar a ideia de recomendação para um cenário assistencial multiprofissional, no qual especialidade, turno, carga e nível de suporte precisam ser considerados. Além disso, o sistema gera justificativas simples para apoiar a validação humana.

## Metodologia

A metodologia foi dividida em cinco etapas: definição do problema, geração do conjunto de dados, criação da pontuação por regras, treinamento dos modelos supervisionados e avaliação. Como não havia uma base real consolidada de vínculos, utilizou-se um conjunto sintético, sem dados pessoais reais, composto por 60 pacientes, 15 profissionais e 900 combinações paciente-profissional.

A pontuação por regras atribui pesos para compatibilidade entre necessidade e especialidade, igualdade de turno, menor ocupação, experiência e atendimento a casos de alta complexidade. Esse score varia de 0 a 100 e funciona como linha de base interpretável.

Na etapa de aprendizagem de máquina, os atributos categóricos foram transformados por one-hot encoding e os numéricos foram normalizados. A base foi dividida em 75% para treino e 25% para teste, preservando a proporção da classe positiva. Os modelos treinados foram Regressão Logística e Random Forest. Para gerar recomendações, os profissionais foram ordenados pela probabilidade prevista pelo melhor modelo.

## Resultados

A Tabela 1 apresenta as métricas dos métodos avaliados. A pontuação por regras obteve boa revocação, mas menor precisão. A Regressão Logística melhorou o equilíbrio geral, enquanto o Random Forest apresentou o melhor desempenho, com acurácia de 0,978 e F1-score de 0,921.

| Método | Acurácia | Precisão | Recall | F1-score |
|---|---:|---:|---:|---:|
| Pontuação por regras | 0.911 | 0.600 | 0.931 | 0.730 |
| Regressão Logística | 0.938 | 0.674 | 1.000 | 0.806 |
| Random Forest | 0.978 | 0.853 | 1.000 | 0.921 |

O sistema também gera recomendações ranqueadas. Por exemplo, para uma paciente fictícia com necessidade de motricidade, o modelo indicou profissionais de Fisioterapia e Terapia Ocupacional, apresentando justificativas como boa compatibilidade geral, carga disponível, turno compatível e experiência relevante. Esse tipo de explicação facilita a validação pela equipe responsável.

## Conclusões

Este trabalho apresentou uma proposta de recomendação inteligente de vínculos entre pacientes e profissionais em sistemas assistenciais. A abordagem foi motivada pela ausência de uma relação explícita entre pacientes e profissionais em bases importadas ou views de banco de dados.

Os resultados indicaram que a aprendizagem de máquina pode melhorar a recomendação quando comparada a uma pontuação manual. O Random Forest obteve o melhor desempenho entre os métodos avaliados. Ainda assim, a solução deve ser entendida apenas como apoio à decisão: a validação final do vínculo deve permanecer com a equipe da instituição.

Como limitações, destaca-se o uso de dados sintéticos e regras de rotulação simuladas. Como trabalhos futuros, pretende-se validar o modelo com dados reais anonimizados, incluir histórico de atendimentos, agenda e feedback dos profissionais, além de integrar a recomendação ao sistema existente.

## Referências

BREIMAN, Leo. Random forests. Machine Learning, v. 45, n. 1, p. 5-32, 2001. DOI: 10.1023/A:1010933404324.

HAN, Qiwei; JI, Mengxin; MARTINEZ DE RITUERTO DE TROYA, Inigo; GAUR, Manas; ZEJNILOVIC, Leid. A hybrid recommender system for patient-doctor matchmaking in primary care. arXiv preprint arXiv:1808.03265, 2018.

PAIXÃO, Gabriel M. M. et al. Machine learning na medicina: revisão e aplicabilidade. Arquivos Brasileiros de Cardiologia, 2022.

PEDREGOSA, Fabian et al. Scikit-learn: machine learning in Python. Journal of Machine Learning Research, v. 12, p. 2825-2830, 2011.

RICCI, Francesco; ROKACH, Lior; SHAPIRA, Bracha. Introduction to recommender systems handbook. In: RICCI, Francesco et al. (ed.). Recommender Systems Handbook. Boston: Springer, 2011. p. 1-35.

TRAN, Thi Ngoc Trang et al. Recommender systems in the healthcare domain: state-of-the-art and research issues. Journal of Intelligent Information Systems, v. 57, p. 171-201, 2021. DOI: 10.1007/s10844-020-00633-6.
