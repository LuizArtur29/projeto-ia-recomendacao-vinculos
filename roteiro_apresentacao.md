# Roteiro de apresentação breve

## 1. Problema

Nosso sistema possui pacientes e profissionais vindos do banco de dados, mas não existe uma relação explícita dizendo qual profissional acompanha qual paciente. Uma solução simples seria mostrar todos os pacientes para todos os profissionais, mas isso reduz o controle organizacional. Então propomos usar IA para sugerir vínculos entre pacientes e profissionais.

## 2. Ideia da solução

Criamos um sistema de recomendação que ranqueia profissionais para cada paciente. A recomendação considera:

- necessidade principal do paciente;
- especialidade do profissional;
- turno;
- carga atual;
- experiência;
- nível de suporte do paciente.

## 3. Dataset

Como não havia uma base real consolidada, criamos dados sintéticos:

- 60 pacientes fictícios;
- 15 profissionais fictícios;
- 900 combinações paciente-profissional;
- cada combinação recebeu o rótulo 0 ou 1, indicando se o vínculo é adequado.

## 4. Implementação

Foram implementadas duas abordagens:

1. Pontuação por regras, usada como baseline;
2. Aprendizagem de Máquina supervisionada, usando Regressão Logística e Random Forest.

O sistema também gera uma justificativa simples para cada recomendação, como turno compatível, carga disponível e experiência relevante.

## 5. Resultados

O Random Forest obteve o melhor desempenho:

- Acurácia: 0.978;
- Precisão: 0.853;
- Recall: 1.000;
- F1-score: 0.921.

Isso indica que o modelo conseguiu identificar bem os vínculos adequados na base sintética.

## 6. Conclusão

O projeto mostra que IA pode ajudar na recomendação de vínculos entre pacientes e profissionais, servindo como apoio à decisão. A solução não substitui a equipe humana, mas pode facilitar o cadastro de vínculos e a organização do atendimento.

## 7. Próximos passos

- Testar com dados reais anonimizados;
- incluir histórico de atendimentos;
- considerar disponibilidade de agenda;
- integrar a recomendação ao sistema real.
