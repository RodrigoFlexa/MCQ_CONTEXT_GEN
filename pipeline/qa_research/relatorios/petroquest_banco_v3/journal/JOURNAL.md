# Métricas do journal: banco PetroQuest v3

Gerado por `experimento_ab/metricas_journal.py`. Definições no docstring do módulo (as mesmas do artigo).

## Tabela 4: funil

| Stage | Questions | Removed | Removal rate (%) |
|---|---:|---:|---:|
| Proposed by the generator | 97,184 | - | - |
| Approved by the Judge | 43,438 | 53,746 | 55.3 |
| Reference answer fully supported by the source | 35,738 | 7,700 | 17.7 |
| Unique (one per knowledge item, across all runs) | 8,150 | 27,588 | 77.2 |
| After pruning and uniqueness review | 7,806 | 344 | 4.2 |

Chamadas de geração: 38,797. Retenção do proposto ao banco: 8.0%. Grupos sem representante válido: 342; sem revisão: 2. Substitutas: 998. Vereditos corrigidos na revisão: 417.
Poda (tentativas cortadas por regra): {'R13': 428, 'R2': 57, 'R5': 710, 'R6': 6, 'R9': 141}.
Motivos do Judge: {'atalho': 48418, 'varias_respostas': 7640, 'depende_do_documento': 1475, 'nao_unico': 551, 'fora_da_fonte': 384, 'bloqueio': 7}.
Sustentação: {'totalmente_sustentado': 35738, 'suporte_insuficiente': 7663, 'contradicao': 29, 'inconclusivo': 4, 'bloqueio_provedor': 4}.

## Tabela 5: composição

7806 questões, 40 temas, 82 a 349 por tema (mediana 189). Aplicação (diagnóstico, decisão, procedimento): 57.8%. Com cenário: 7237 (92.7%). Com resposta generalista plausível: 7806 (100.0%). Compostas: 314. Evidência em 2 blocos ou mais: 2177.

| Type | Questions | % | | Level | Empirical | % |
|---|---:|---:|---|---|---:|---:|
| Diagnosis | 1,607 | 20.6 | | Easy | 1,471 | 18.8 |
| Procedure | 1,499 | 19.2 | | Medium | 3,595 | 46.1 |
| Decision | 1,404 | 18.0 | | Hard | 2,740 | 35.1 |
| Consequence | 1,202 | 15.4 | | | | |
| Mechanism | 1,181 | 15.1 | | | | |
| Concept | 913 | 11.7 | | | | |

## Divisão

1296 grupos (maior: 53). treino: 5457 (40 temas, mínimo 57 por tema), validacao: 788 (40 temas, mínimo 8 por tema), teste: 1561 (40 temas, mínimo 17 por tema).

## Tabela 6 (teste, n = 1561)

| Model | Closed-book | Open-book | Δ | F1 closed | F1 open | ΔF1 |
|---|---|---|---:|---:|---:|---:|
| GPT-4.1 mini | 27.4 (25.2–29.6) | 72.6 (70.4–74.8) | +45.3 | 25 | 40 | +16 |
| GPT-4.1 | 48.4 (46.0–50.9) | 85.8 (84.0–87.5) | +37.4 | 34 | 50 | +16 |
| GPT-5 mini | 55.0 (52.5–57.4) | 83.3 (81.3–85.0) | +28.3 | 34 | 49 | +15 |
| GPT-5 | 77.6 (75.4–79.6) | 96.2 (95.2–97.1) | +18.6 | 47 | 66 | +19 |
| GPT-5.4† | 81.2 (79.2–83.1) | 97.9 (97.0–98.5) | +16.7 | 49 | 62 | +13 |
| Llama 3.1 8B | 7.1 (5.9–8.5) | 38.8 (36.4–41.2) | +31.7 | 19 | 34 | +16 |
| Llama 3.3 70B | 17.8 (15.9–19.7) | 49.4 (46.9–51.8) | +31.6 | 23 | 50 | +26 |

### Tabela 7 (teste): fechado / aberto

| Model | Concept (n = 184) | Mechanism (n = 237) | Consequence (n = 240) | Diagnosis (n = 321) | Decision (n = 279) | Procedure (n = 300) |
|---|---|---|---|---|---|---|
| GPT-4.1 mini | 23.9 / 86.4 | 30.4 / 71.7 | 26.7 / 64.6 | 29.9 / 64.5 | 31.5 / 76.7 | 21.0 / 76.3 |
| GPT-4.1 | 44.6 / 92.4 | 54.9 / 84.4 | 48.3 / 83.8 | 51.1 / 82.6 | 50.2 / 88.9 | 41.3 / 85.3 |
| GPT-5 mini | 53.8 / 91.8 | 65.4 / 79.3 | 57.9 / 81.7 | 56.4 / 81.9 | 55.9 / 87.5 | 42.7 / 80.0 |
| GPT-5 | 79.3 / 98.9 | 80.6 / 95.8 | 74.6 / 95.4 | 83.5 / 96.6 | 77.4 / 96.4 | 70.3 / 95.0 |
| GPT-5.4† | 82.1 / 99.5 | 88.6 / 97.9 | 80.0 / 98.3 | 86.6 / 97.8 | 80.6 / 97.5 | 70.7 / 97.0 |
| Llama 3.1 8B | 5.4 / 60.9 | 8.0 / 29.5 | 7.1 / 30.0 | 4.4 / 25.9 | 9.7 / 50.9 | 8.0 / 42.0 |
| Llama 3.3 70B | 22.8 / 82.1 | 16.9 / 34.6 | 21.2 / 44.6 | 16.9 / 38.1 | 17.9 / 59.1 | 13.3 / 47.7 |
| Mean (four independent) | 50.4 / 92.4 | 57.8 / 82.8 | 51.9 / 81.4 | 55.2 / 81.4 | 53.8 / 87.4 | 43.8 / 84.2 |

### Figura 5, direita (teste): acurácia sem contexto por dificuldade empírica

| Model | Easy (n = 293) | Medium (n = 720) | Hard (n = 548) |
|---|---|---|---|
| GPT-4.1 mini | 100.0 / 88.4 | 17.4 / 73.8 | 1.6 / 62.8 |
| GPT-4.1 | 100.0 / 96.2 | 60.6 / 87.5 | 4.9 / 78.1 |
| GPT-5 mini | 100.0 / 93.9 | 73.5 / 86.9 | 6.6 / 72.8 |
| GPT-5 | 100.0 / 98.6 | 94.0 / 96.2 | 44.0 / 94.9 |
| GPT-5.4† | 98.0 / 98.0 | 91.4 / 99.0 | 58.9 / 96.4 |
| Llama 3.1 8B | 17.1 / 43.0 | 6.7 / 41.0 | 2.4 / 33.6 |
| Llama 3.3 70B | 45.4 / 59.0 | 17.2 / 51.2 | 3.7 / 41.7 |

### Figura 5, esquerda (teste): acurácia sem contexto / com contexto por dificuldade cognitiva

| Model | Easy (n = 162) | Medium (n = 1086) | Hard (n = 313) |
|---|---|---|---|
| GPT-4.1 mini | 36.4 / 86.4 | 28.1 / 72.9 | 20.1 / 64.5 |
| GPT-4.1 | 58.0 / 96.3 | 50.2 / 85.2 | 37.4 / 82.7 |
| GPT-5 mini | 63.0 / 92.6 | 56.1 / 82.9 | 47.0 / 79.9 |
| GPT-5 | 89.5 / 98.8 | 77.3 / 96.5 | 72.2 / 93.9 |
| GPT-5.4† | 91.4 / 98.8 | 81.1 / 97.9 | 76.4 / 97.4 |
| Llama 3.1 8B | 10.5 / 50.0 | 7.1 / 39.7 | 5.4 / 29.7 |
| Llama 3.3 70B | 29.0 / 72.2 | 17.5 / 49.7 | 12.8 / 36.4 |

## Tabela 6 (banco, n = 7806)

| Model | Closed-book | Open-book | Δ | F1 closed | F1 open | ΔF1 |
|---|---|---|---:|---:|---:|---:|
| GPT-4.1 mini | 28.7 (27.8–29.8) | 71.8 (70.8–72.8) | +43.1 | 25 | 40 | +15 |
| GPT-4.1 | 48.9 (47.8–50.0) | 85.4 (84.6–86.2) | +36.5 | 34 | 50 | +16 |
| GPT-5 mini | 55.5 (54.4–56.6) | 82.9 (82.0–83.7) | +27.4 | 35 | 48 | +14 |
| GPT-5 | 77.8 (76.8–78.7) | 96.5 (96.1–96.9) | +18.7 | 47 | 65 | +19 |
| GPT-5.4† | 81.5 (80.7–82.4) | 98.2 (97.9–98.5) | +16.7 | 49 | 62 | +13 |
| Llama 3.1 8B | 9.3 (8.7–9.9) | 37.6 (36.5–38.7) | +28.3 | 19 | 34 | +15 |
| Llama 3.3 70B | 16.8 (16.0–17.6) | 48.8 (47.6–49.9) | +32.0 | 23 | 50 | +28 |

### Tabela 7 (banco): fechado / aberto

| Model | Concept (n = 913) | Mechanism (n = 1181) | Consequence (n = 1202) | Diagnosis (n = 1607) | Decision (n = 1404) | Procedure (n = 1499) |
|---|---|---|---|---|---|---|
| GPT-4.1 mini | 30.6 / 86.3 | 31.6 / 70.1 | 29.6 / 67.1 | 29.4 / 63.0 | 28.3 / 76.3 | 24.4 / 73.2 |
| GPT-4.1 | 51.6 / 92.9 | 56.3 / 83.9 | 47.3 / 82.7 | 49.9 / 81.5 | 48.9 / 87.9 | 41.6 / 86.1 |
| GPT-5 mini | 59.6 / 92.8 | 61.1 / 81.7 | 57.3 / 79.8 | 55.6 / 80.1 | 55.6 / 85.6 | 46.9 / 80.5 |
| GPT-5 | 82.3 / 98.5 | 82.0 / 95.0 | 74.4 / 95.9 | 81.7 / 95.6 | 76.8 / 97.0 | 71.0 / 97.3 |
| GPT-5.4† | 83.2 / 99.1 | 86.7 / 98.3 | 79.1 / 97.8 | 86.6 / 97.4 | 81.3 / 98.3 | 73.2 / 98.7 |
| Llama 3.1 8B | 7.3 / 56.6 | 9.7 / 30.1 | 11.7 / 32.5 | 8.5 / 24.0 | 9.5 / 47.4 | 8.7 / 41.3 |
| Llama 3.3 70B | 23.1 / 79.4 | 15.0 / 34.0 | 17.1 / 43.5 | 15.0 / 38.0 | 19.4 / 58.8 | 13.5 / 48.0 |
| Mean (four independent) | 56.0 / 92.6 | 57.8 / 82.7 | 52.1 / 81.4 | 54.2 / 80.1 | 52.4 / 86.7 | 46.0 / 84.3 |

### Figura 5, direita (banco): acurácia sem contexto por dificuldade empírica

| Model | Easy (n = 1471) | Medium (n = 3595) | Hard (n = 2740) |
|---|---|---|---|
| GPT-4.1 mini | 100.0 / 87.4 | 20.1 / 73.9 | 1.8 / 60.8 |
| GPT-4.1 | 100.0 / 94.2 | 61.5 / 88.1 | 5.0 / 77.1 |
| GPT-5 mini | 100.0 / 94.5 | 74.6 / 86.9 | 6.6 / 71.3 |
| GPT-5 | 100.0 / 98.8 | 93.1 / 97.0 | 45.7 / 94.6 |
| GPT-5.4† | 97.6 / 98.3 | 92.0 / 98.5 | 59.2 / 97.8 |
| Llama 3.1 8B | 22.3 / 45.0 | 9.0 / 37.9 | 2.7 / 33.2 |
| Llama 3.3 70B | 41.9 / 62.5 | 16.5 / 49.9 | 3.7 / 39.9 |

### Figura 5, esquerda (banco): acurácia sem contexto / com contexto por dificuldade cognitiva

| Model | Easy (n = 785) | Medium (n = 5446) | Hard (n = 1575) |
|---|---|---|---|
| GPT-4.1 mini | 40.8 / 85.1 | 29.4 / 72.5 | 20.4 / 62.7 |
| GPT-4.1 | 62.2 / 92.9 | 50.0 / 85.6 | 38.3 / 81.1 |
| GPT-5 mini | 69.4 / 92.9 | 56.3 / 83.1 | 45.8 / 77.0 |
| GPT-5 | 87.8 / 98.6 | 78.4 / 96.7 | 70.5 / 94.9 |
| GPT-5.4† | 89.0 / 99.0 | 81.8 / 98.2 | 76.8 / 98.0 |
| Llama 3.1 8B | 13.4 / 52.7 | 9.0 / 38.3 | 8.1 / 27.7 |
| Llama 3.3 70B | 29.6 / 70.8 | 16.7 / 49.6 | 10.6 / 35.0 |

## Dificuldade cognitiva (7806 classificadas)

Níveis: {'facil': 785, 'media': 5446, 'dificil': 1575}.
Cognitiva (linhas) x empírica (colunas): {'facil': {'facil': 252, 'media': 367, 'dificil': 166}, 'media': {'facil': 1029, 'media': 2568, 'dificil': 1849}, 'dificil': {'facil': 190, 'media': 660, 'dificil': 725}}.

## Verificação final (amostra de 8789)

Decisão: {'reescrever': 901, 'manter': 7081, 'aceitar': 799, 'descartar': 8}. Gabarito: {'correto': 8284, 'discutivel': 498, 'incorreto': 7}. Fontes externas: {'sem_evidencia': 4710, 'confirma': 4049, 'contradiz': 30}.
Critérios: {'autocontencao': {'ok': 8663, 'ajustado': 22, 'falha': 104}, 'clareza': {'falha': 797, 'ok': 7239, 'ajustado': 753}, 'correcao_tecnica': {'ok': 6629, 'ajustado': 2109, 'falha': 51}, 'especificidade': {'ok': 4056, 'ajustado': 4629, 'falha': 104}, 'nao_trivialidade': {'ok': 8787, 'falha': 2}, 'suficiencia': {'falha': 737, 'ok': 7831, 'ajustado': 221}, 'unicidade': {'falha': 895, 'ok': 6434, 'ajustado': 1460}}.
