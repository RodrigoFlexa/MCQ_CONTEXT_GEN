# Métricas do journal com o banco v3 como resultado final (10/12/2026)

Premissa: as 7.418 questões do banco v3 são o PetroQuest publicado; a ablação (Tabelas 2 e 3, Figuras 3 e 4 por configuração) fica como está no artigo. Números do banco ANTES do refinamento final (verif3, ainda rodando no servidor); depois dele, basta rodar de novo `python -m pipeline.qa_research.experimento_ab.metricas_journal` e `texto_journal`.

Código: `experimento_ab/metricas_journal.py` e `experimento_ab/texto_journal.py`. Saída: `relatorios/petroquest_banco_v3/journal/` (JOURNAL.md, metricas.json, texto.json, divisao.json com os ids de treino, validação e teste).

## Sobre "mais de 8 mil"
- 8.172 válidas únicas saíram da deduplicação (principal + loops); juntando os grupos equivalentes, 8.150 conhecimentos distintos.
- Desses, 730 grupos ficaram sem nenhum representante válido na revisão de unicidade e 2 ficaram sem revisão: o banco tem 7.418.
- Para o artigo, o número publicado é 7.418 (o 8.150 aparece no funil). O verif3 pode resgatar parte das R5 e descartar outras.

## Tabela 4: funil

| Stage | Questions | Removed | Removal rate (%) |
|---|---:|---:|---:|
| Proposed by the generator | 97,184 | - | - |
| Approved by the Judge | 43,438 | 53,746 | 55.3 |
| Reference answer fully supported by the source | 35,738 | 7,700 | 17.7 |
| Unique (one per knowledge item, across all runs) | 8,150 | 27,588 | 77.2 |
| After pruning and uniqueness review | 7,418 | 732 | 9.0 |

- 38.797 chamadas de geração (principal 9.981 + loops). Retenção do proposto ao banco: 7,6% (antes 6,5%).
- Mudou a ORDEM em relação ao texto: a sustentação vem antes da deduplicação, e há uma deduplicação única, incremental, para todas as campanhas (as duas linhas antigas "within run" e "across runs" viram uma). Ajustar 5.3 e 6.3.
- Os 97.184 propostos incluem 20.061 reescritas do loop de reparo (revisões de reprovadas, que o Algoritmo 1 já prevê).
- Motivos do Judge (todas as reprovações): atalho 48.418, várias respostas 7.640, depende do documento 1.475, não único 551, fora da fonte 384.
- Sustentação: 35.738 totalmente sustentadas, 7.663 com suporte insuficiente, 29 com contradição.
- Revisão final: 1.764 tentativas cortadas (R5 outra resposta correta 1.573, ou 89,2%; R9 enunciado dependente 137; R2 resposta no enunciado 49; R6 vago 5). 727 conhecimentos foram salvos por um equivalente substituto. 409 vereditos de avaliação foram corrigidos pela revisão.

## Tabela 5 e Seção 6.4: composição

| Type | Questions | % |
|---|---:|---:|
| Diagnosis | 1,536 | 20.7 |
| Procedure | 1,425 | 19.2 |
| Decision | 1,345 | 18.1 |
| Mechanism | 1,134 | 15.3 |
| Consequence | 1,113 | 15.0 |
| Concept | 865 | 11.7 |

| Empirical level | Questions | % |
|---|---:|---:|
| Easy (p = 1) | 2,061 | 27.8 |
| Medium (0.5 ≤ p < 1) | 3,271 | 44.1 |
| Hard (p < 0.5) | 2,086 | 28.1 |

- Distribuição de p (painel de 4, sem contexto): 0 (nenhum acerta) 839; 0,25: 1.246; 0,5: 1.504; 0,75: 1.766; 1: 2.061. Em 6 questões falta um veredito do painel; para elas p usa só os modelos julgados.
- 40 temas, 70 a 333 questões por tema (mediana 183; menor 08_04, maior 02_11).
- Aplicação (diagnóstico, decisão e procedimento): 58,0%.
- Com cenário operacional: 6.879 (92,7%). Todo diagnóstico e quase toda decisão (1.344 de 1.345) têm cenário.
- Com resposta generalista plausível registrada: 7.418 (100%).
- Compostas (dois blocos): 300. Evidência em 2 blocos ou mais: 2.088 (28,1%); 2,26 trechos de evidência por questão.
- Por área (questões / temas): Production and processing 2,776 / 12; Operational safety and risk management 952 / 7; Maintenance, inspection, and asset integrity 814 / 5; Occupational safety, health, and environment 735 / 5; Ballast, stability, mooring, offloading, and cargo tanks 614 / 3; Utilities and power generation 568 / 2; Subsea operations, wells, and risers 419 / 2; Logistics, supply, and cargo handling 267 / 2; Decommissioning and life-cycle management 173 / 1; Business performance management (KPI) 100 / 1.
- Palavras: pergunta 33,5 em média (mediana 33; P5 a P95 de 23 a 45); gabarito 4,7 (mediana 5; máximo 14; 64,3% com até 5 palavras).
- Consequência deixou de ser rara (15,0%, antes 4,2%): o parágrafo da Seção 6.4 sobre "consequence questions account for only 4.2%" precisa ser reescrito.
- Ainda falta a coluna cognitiva (ver "O que falta").

## Divisão treino, validação e teste (Seção 6.1)
- 70/10/20 por grupo sem vazamento: mesmo bloco foco (as compostas unem os dois blocos) e TF-IDF ≥ 0,45 no mesmo tema. 1.108 grupos (maior 55). Estratificada por tema, tipo, dificuldade empírica e origem; semente 20261210.
- Treino 5.182, validação 752, teste 1.484. Os 40 temas estão nos três conjuntos (mínimo por tema: 49, 7 e 14).
- No teste: conceito 172, mecanismo 225, consequência 221, diagnóstico 304, decisão 274, procedimento 288; fácil 411, média 655, difícil 418.

## Tabela 6: modelos no teste (n = 1.484)

| Model | Closed-book | Open-book | Δ | F1 closed | F1 open | ΔF1 |
|---|---|---|---:|---:|---:|---:|
| GPT-4.1 mini | 39.5 (37.0–42.0) | 76.8 (74.6–78.9) | +37.3 | 12 | 32 | +20 |
| GPT-4.1 | 57.9 (55.4–60.4) | 87.9 (86.2–89.5) | +30.1 | 18 | 42 | +24 |
| GPT-5 mini | 63.5 (61.0–65.9) | 86.5 (84.7–88.2) | +23.0 | 18 | 36 | +18 |
| GPT-5 | 79.6 (77.5–81.6) | 96.7 (95.7–97.5) | +17.0 | 24 | 53 | +28 |
| GPT-5.4† | 82.4 (80.4–84.3) | 98.4 (97.6–98.9) | +16.0 | 27 | 52 | +24 |

Banco inteiro (n = 7.418), se quiser ICs mais estreitos: GPT-4.1 mini 39,4 / 76,3; GPT-4.1 57,6 / 87,0; GPT-5 mini 63,0 / 85,8; GPT-5 80,0 / 96,5; GPT-5.4 82,5 / 98,5 (detalhes no .tex).

Frases da 6.5 com os números novos:
- Sem contexto, de 39,5% (GPT-4.1 mini) a 79,6% (GPT-5): o GPT-5 deixa 20,4% sem resposta totalmente correta.
- Com contexto, ganho de 17,0 a 37,3 pontos. O GPT-4.1 mini com evidência (76,8%) fica perto do GPT-5 sem ela (79,6%).
- Parciais (banco): sem contexto, de 9,3% (GPT-5) a 26,0% (GPT-4.1 mini); com contexto, de 2,3% a 11,7%.
- Mesmo com contexto, em 81 questões nenhum dos 4 modelos independentes acerta, e em 112 o GPT-5.4 erra. Sem contexto, 536 ficam sem acerto de nenhum dos 5.

## Tabela 7: por tipo no teste (fechado / aberto)

| Model | Concept (172) | Mechanism (225) | Consequence (221) | Diagnosis (304) | Decision (274) | Procedure (288) |
|---|---|---|---|---|---|---|
| GPT-4.1 mini | 36.6 / 90.1 | 44.0 / 73.3 | 41.6 / 73.3 | 42.8 / 68.4 | 39.1 / 82.8 | 33.0 / 77.4 |
| GPT-4.1 | 57.6 / 95.3 | 64.4 / 85.8 | 50.7 / 87.8 | 64.8 / 84.9 | 58.0 / 90.1 | 51.0 / 86.5 |
| GPT-5 mini | 60.5 / 96.5 | 67.1 / 84.9 | 60.6 / 83.3 | 69.1 / 82.6 | 65.0 / 88.0 | 57.3 / 87.2 |
| GPT-5 | 83.7 / 98.8 | 84.9 / 96.4 | 73.3 / 95.9 | 87.5 / 96.7 | 77.7 / 97.4 | 71.5 / 95.5 |
| GPT-5.4† | 84.3 / 99.4 | 88.4 / 97.8 | 77.4 / 97.7 | 90.5 / 98.0 | 84.3 / 99.3 | 70.1 / 98.3 |
| Mean (four models)‡ | 59.6 / 95.2 | 65.1 / 85.1 | 56.6 / 85.1 | 66.0 / 83.1 | 59.9 / 89.6 | 53.2 / 86.6 |

‡ Média sem ponderar dos 4 modelos independentes (sem os Llama, que ainda não rodaram neste banco).

A leitura do texto atual muda:
- Sem contexto, os tipos mais difíceis agora são procedimento (53,2%) e consequência (56,6%). Diagnóstico deixou de ser difícil sem contexto (66,0%, o maior).
- Com contexto, diagnóstico continua com a menor acurácia (83,1%) e o menor ganho junto com mecanismo (+17,1 e +20,0).
- Procedimento (+33,4) e conceito (+35,6) são os que mais ganham com a evidência.
- Assim, "application-oriented questions are the hardest without evidence" deixa de valer para diagnóstico. A ideia de que a passagem descreve um procedimento mas não resolve o diagnóstico continua sustentada pelo aberto.

## Figura 5, direita: fechado por dificuldade empírica (teste)

| Model | Easy (n = 411) | Medium (n = 655) | Hard (n = 418) |
|---|---:|---:|---:|
| GPT-4.1 mini | 100.0 | 23.8 | 4.5 |
| GPT-4.1 | 100.0 | 64.9 | 5.5 |
| GPT-5 mini | 100.0 | 73.1 | 12.4 |
| GPT-5 | 100.0 | 92.2 | 40.0 |
| GPT-5.4† | 99.3 | 88.4 | 56.5 |

Fora do painel, só o GPT-5.4 confirma por enquanto a ordem (99,3 → 88,4 → 56,5). No artigo, esse papel é dos Llama.

## Figura 4 e Tabela 3: linha "Final PetroQuest mean" (banco v3)
- Surpresa: 7,40 bits/token (IC 95% 7,37 a 7,44; amostra de 25 por tema: 7,41).
- Palavras raras: 10,8% (10,4 a 11,2).
- Sobreposição da resposta: 16,8% (15,8 a 17,6).
- Self-BLEU por tema: 0,12, rarefeito a 88 questões por tema como nas configurações; 0,17 com todas as questões de cada tema (Example bank na Tabela 3: 0,19).
- Vendi Score (soma por tema, e5): 3.716 distintos efetivos em 7.418 questões.
- A régua foi conferida com o artigo (mesmas questões da ablação), porque o script antigo não estava no repositório:
  - Self-BLEU: 0,71 / 0,34 / 0,23 / 0,22 / 0,19 contra 0,72 / 0,35 / 0,23 / 0,22 / 0,19.
  - Sobreposição: 9,1 / 23,6 / 18,0 / 17,3 / 17,5 contra 9,1 / 23,5 / 17,8 / 17,2 / 17,4.
  - Palavras raras: 15,4 / 12,1 / 9,4 / 9,5 / 10,0 contra 15,5 / 12,1 / 9,2 / 9,2 / 9,6.
  - Surpresa: 6,09 / 7,05 / 7,17 / 7,19 / 7,22 contra 6,02 / 7,00 / 7,08 / 7,12 / 7,18.
  - A linha do banco pode ir na figura sem refazer as configurações; a diferença é de até 0,4 ponto.

## Seção 7.4: qualidade automática (amostra aleatória de 200, calibração do refinamento)
- Gabarito: 193 corretos (96,5%), 7 discutíveis, 0 incorretos.
- Fontes externas (busca nos corpora): confirmam 93 (46,5%), sem evidência 107, contradizem 0.
- Critérios com falha:
  - suficiência 10 (5%);
  - unicidade 10 (5%);
  - clareza 9;
  - especificidade 3;
  - autocontenção 1;
  - não trivialidade 0.
- Decisão: manter 183, aceitar sinônimo 7, reescrever 10, descartar 0.
- Esses números são do prompt v1 da calibração. O verif3 (prompt v2, banco inteiro) vai substituí-los.

## O que falta (precisa rodar)
1. Dificuldade cognitiva do banco v3 (coluna da Tabela 5, Figura 5 esquerda, parágrafo "two labels single out different items"). No servidor:
   `bash pipeline/qa_research/rodar_dificuldade_v3.sh --banco pipeline/qa_research/relatorios/petroquest_banco_v3`.
   São 7.418 chamadas ao GPT-5.4; o script já refaz as métricas do journal no fim. Rodar depois do verif3.
2. Llama 3.1 8B e 3.3 70B no banco v3 (Tabelas 6 e 7, Figura 5, a validação da ordem empírica fora do painel). O `responder_vllm.py` e o juiz `avaliar-externos` ainda apontam para o banco v1; precisam ser adaptados ao v3. Depois disso, rodam na DL-28.
3. Avaliação do especialista (Seção 7.3): concordância entre anotadores e notas. Não existe ainda para o v3.
4. Abstract e highlights.
