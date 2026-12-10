# Métricas do journal: banco PetroQuest v3

Gerado por `experimento_ab/metricas_journal.py`. Definições no docstring do módulo (as mesmas do artigo).

## Tabela 4: funil

| Stage | Questions | Removed | Removal rate (%) |
|---|---:|---:|---:|
| Proposed by the generator | 97,184 | - | - |
| Approved by the Judge | 43,438 | 53,746 | 55.3 |
| Reference answer fully supported by the source | 35,738 | 7,700 | 17.7 |
| Unique (one per knowledge item, across all runs) | 8,150 | 27,588 | 77.2 |
| After pruning and uniqueness review | 7,418 | 732 | 9.0 |

Chamadas de geração: 38,797. Retenção do proposto ao banco: 7.6%. Grupos sem representante válido: 730; sem revisão: 2. Substitutas: 727. Vereditos corrigidos na revisão: 409.
Poda (tentativas cortadas por regra): {'R2': 49, 'R5': 1573, 'R6': 5, 'R9': 137}.
Motivos do Judge: {'atalho': 48418, 'varias_respostas': 7640, 'depende_do_documento': 1475, 'nao_unico': 551, 'fora_da_fonte': 384, 'bloqueio': 7}.
Sustentação: {'totalmente_sustentado': 35738, 'suporte_insuficiente': 7663, 'contradicao': 29, 'inconclusivo': 4, 'bloqueio_provedor': 4}.

## Tabela 5: composição

7418 questões, 40 temas, 70 a 333 por tema (mediana 183). Aplicação (diagnóstico, decisão, procedimento): 58.0%. Com cenário: 6879 (92.7%). Com resposta generalista plausível: 7418 (100.0%). Compostas: 300. Evidência em 2 blocos ou mais: 2088.

| Type | Questions | % | | Level | Empirical | % |
|---|---:|---:|---|---|---:|---:|
| Diagnosis | 1,536 | 20.7 | | Easy | 2,061 | 27.8 |
| Procedure | 1,425 | 19.2 | | Medium | 3,271 | 44.1 |
| Decision | 1,345 | 18.1 | | Hard | 2,086 | 28.1 |
| Mechanism | 1,134 | 15.3 | | | | |
| Consequence | 1,113 | 15.0 | | | | |
| Concept | 865 | 11.7 | | | | |

## Divisão

1108 grupos (maior: 55). treino: 5182 (40 temas, mínimo 49 por tema), validacao: 752 (40 temas, mínimo 7 por tema), teste: 1484 (40 temas, mínimo 14 por tema).

## Tabela 6 (teste, n = 1484)

| Model | Closed-book | Open-book | Δ | F1 closed | F1 open | ΔF1 |
|---|---|---|---:|---:|---:|---:|
| GPT-4.1 mini | 39.5 (37.0–42.0) | 76.8 (74.6–78.9) | +37.3 | 12 | 32 | +20 |
| GPT-4.1 | 57.9 (55.4–60.4) | 87.9 (86.2–89.5) | +30.1 | 18 | 42 | +24 |
| GPT-5 mini | 63.5 (61.0–65.9) | 86.5 (84.7–88.2) | +23.0 | 18 | 36 | +18 |
| GPT-5 | 79.6 (77.5–81.6) | 96.7 (95.7–97.5) | +17.0 | 24 | 53 | +28 |
| GPT-5.4† | 82.4 (80.4–84.3) | 98.4 (97.6–98.9) | +16.0 | 27 | 52 | +24 |

### Tabela 7 (teste): fechado / aberto

| Model | Concept (n = 172) | Mechanism (n = 225) | Consequence (n = 221) | Diagnosis (n = 304) | Decision (n = 274) | Procedure (n = 288) |
|---|---|---|---|---|---|---|
| GPT-4.1 mini | 36.6 / 90.1 | 44.0 / 73.3 | 41.6 / 73.3 | 42.8 / 68.4 | 39.1 / 82.8 | 33.0 / 77.4 |
| GPT-4.1 | 57.6 / 95.3 | 64.4 / 85.8 | 50.7 / 87.8 | 64.8 / 84.9 | 58.0 / 90.1 | 51.0 / 86.5 |
| GPT-5 mini | 60.5 / 96.5 | 67.1 / 84.9 | 60.6 / 83.3 | 69.1 / 82.6 | 65.0 / 88.0 | 57.3 / 87.2 |
| GPT-5 | 83.7 / 98.8 | 84.9 / 96.4 | 73.3 / 95.9 | 87.5 / 96.7 | 77.7 / 97.4 | 71.5 / 95.5 |
| GPT-5.4† | 84.3 / 99.4 | 88.4 / 97.8 | 77.4 / 97.7 | 90.5 / 98.0 | 84.3 / 99.3 | 70.1 / 98.3 |
| Mean (four independent) | 59.6 / 95.2 | 65.1 / 85.1 | 56.6 / 85.1 | 66.0 / 83.1 | 59.9 / 89.6 | 53.2 / 86.6 |

### Figura 5, direita (teste): acurácia sem contexto por dificuldade empírica

| Model | Easy (n = 411) | Medium (n = 655) | Hard (n = 418) |
|---|---|---|---|
| GPT-4.1 mini | 100.0 / 91.7 | 23.8 / 75.1 | 4.5 / 64.8 |
| GPT-4.1 | 100.0 / 96.1 | 64.9 / 90.1 | 5.5 / 76.6 |
| GPT-5 mini | 100.0 / 98.1 | 73.1 / 86.7 | 12.4 / 74.9 |
| GPT-5 | 100.0 / 99.5 | 92.2 / 96.9 | 40.0 / 93.5 |
| GPT-5.4† | 99.3 / 99.5 | 88.4 / 98.9 | 56.5 / 96.4 |

## Tabela 6 (banco, n = 7418)

| Model | Closed-book | Open-book | Δ | F1 closed | F1 open | ΔF1 |
|---|---|---|---:|---:|---:|---:|
| GPT-4.1 mini | 39.4 (38.3–40.5) | 76.3 (75.3–77.2) | +36.9 | 12 | 31 | +19 |
| GPT-4.1 | 57.6 (56.4–58.7) | 87.0 (86.2–87.8) | +29.5 | 18 | 41 | +22 |
| GPT-5 mini | 63.0 (61.9–64.1) | 85.8 (85.0–86.6) | +22.8 | 18 | 35 | +17 |
| GPT-5 | 80.0 (79.0–80.8) | 96.5 (96.1–96.9) | +16.6 | 25 | 53 | +28 |
| GPT-5.4† | 82.5 (81.6–83.3) | 98.5 (98.2–98.7) | +16.0 | 28 | 52 | +24 |

### Tabela 7 (banco): fechado / aberto

| Model | Concept (n = 865) | Mechanism (n = 1134) | Consequence (n = 1113) | Diagnosis (n = 1536) | Decision (n = 1345) | Procedure (n = 1425) |
|---|---|---|---|---|---|---|
| GPT-4.1 mini | 37.6 / 88.3 | 44.6 / 75.8 | 38.6 / 70.0 | 40.5 / 68.8 | 39.5 / 81.2 | 35.9 / 77.8 |
| GPT-4.1 | 58.8 / 93.4 | 64.9 / 85.1 | 53.8 / 84.5 | 60.7 / 83.5 | 57.9 / 90.6 | 50.2 / 87.1 |
| GPT-5 mini | 64.4 / 94.2 | 69.9 / 87.1 | 60.7 / 81.6 | 66.2 / 83.5 | 62.1 / 87.2 | 55.9 / 84.1 |
| GPT-5 | 84.5 / 98.5 | 85.0 / 95.9 | 74.3 / 95.3 | 84.2 / 96.3 | 79.8 / 97.2 | 73.1 / 96.3 |
| GPT-5.4† | 84.0 / 99.4 | 88.7 / 98.3 | 78.2 / 98.4 | 88.2 / 98.0 | 83.1 / 98.6 | 73.3 / 98.6 |
| Mean (four independent) | 61.3 / 93.6 | 66.1 / 86.0 | 56.9 / 82.9 | 62.9 / 83.0 | 59.8 / 89.1 | 53.7 / 86.3 |

### Figura 5, direita (banco): acurácia sem contexto por dificuldade empírica

| Model | Easy (n = 2061) | Medium (n = 3271) | Hard (n = 2086) |
|---|---|---|---|
| GPT-4.1 mini | 100.0 / 90.9 | 24.5 / 76.6 | 3.0 / 61.3 |
| GPT-4.1 | 100.0 / 96.5 | 63.5 / 88.4 | 6.3 / 75.5 |
| GPT-5 mini | 100.0 / 96.9 | 74.1 / 88.8 | 9.0 / 70.2 |
| GPT-5 | 100.0 / 99.2 | 91.9 / 97.3 | 41.5 / 92.7 |
| GPT-5.4† | 97.9 / 99.5 | 89.8 / 99.0 | 55.8 / 96.7 |

## Verificação final (amostra de 200)

Decisão: {'manter': 183, 'aceitar': 7, 'reescrever': 10}. Gabarito: {'correto': 193, 'discutivel': 7}. Fontes externas: {'sem_evidencia': 107, 'confirma': 93}.
Critérios: {'autocontencao': {'ok': 199, 'falha': 1}, 'clareza': {'ok': 182, 'ajustado': 9, 'falha': 9}, 'correcao_tecnica': {'ok': 148, 'ajustado': 52}, 'especificidade': {'ok': 83, 'ajustado': 114, 'falha': 3}, 'nao_trivialidade': {'ok': 200}, 'suficiencia': {'ok': 188, 'falha': 10, 'ajustado': 2}, 'unicidade': {'ok': 169, 'ajustado': 21, 'falha': 10}}.
