# Geração final v3, loop composta: banco de questões

Mecanismo: retroalimentação sem memória (melhor configuração da ablação v3), datasets externos e convertidas do dataset de múltipla escolha em metade das chamadas. 40 documentos, 1450 blocos foco, visitados até saturar (teto de 3 visitas), 1457 chamadas do gerador.

Válida = aprovada pelo auditor v23, gabarito de até 20 palavras e totalmente sustentada pelos blocos. Única = uma por grupo de questões equivalentes (deduplicação calibrada entre as válidas).

| Etapa | Questões | % das geradas |
|---|---|---|
| Geradas | 1761 | 100% |
| Aprovadas pelo auditor | 894 | 50.8% |
| Válidas | 779 | 44.2% |
| Válidas únicas (banco) | 321 | 18.2% |

## Por visita

| Visita | Geradas | Válidas | Únicas |
|---|---|---|---|
| 1 | 1378 | 591 (42.9%) | 262 |
| 2 | 324 | 150 (46.3%) | 46 |
| 3 | 59 | 38 (64.4%) | 13 |

## Com e sem as convertidas do dataset de múltipla escolha

- Com: 411 válidas de 913 (45.0%).
- Sem: 368 válidas de 848 (43.4%).

## Tipos (únicas)

- decisao: 111
- diagnostico: 109
- procedimento: 61
- consequencia: 28
- mecanismo: 12

## Motivos de reprovação do auditor

- atalho: 660
- varias_respostas: 265
- depende_do_documento: 103
- fora_da_fonte: 4
- nao_unico: 3

## Por documento

| Documento | Blocos | Geradas | Válidas | Únicas |
|---|---|---|---|---|
| 01_01 | 33 | 36 | 7 | 2 |
| 02_01 | 35 | 71 | 40 | 18 |
| 02_02 | 46 | 52 | 28 | 11 |
| 02_03 | 32 | 42 | 24 | 8 |
| 02_04 | 37 | 50 | 28 | 11 |
| 02_05 | 38 | 48 | 26 | 7 |
| 02_06 | 48 | 53 | 20 | 7 |
| 02_07 | 35 | 49 | 30 | 12 |
| 02_08 | 36 | 43 | 25 | 9 |
| 02_09 | 26 | 40 | 21 | 10 |
| 02_10 | 31 | 52 | 33 | 13 |
| 02_11 | 49 | 78 | 47 | 22 |
| 02_12 | 36 | 59 | 32 | 11 |
| 03_01 | 34 | 41 | 22 | 10 |
| 03_02 | 35 | 46 | 22 | 8 |
| 03_03 | 34 | 38 | 19 | 8 |
| 04_01 | 31 | 37 | 21 | 6 |
| 04_02 | 38 | 47 | 26 | 10 |
| 05_01 | 53 | 70 | 30 | 15 |
| 05_02 | 37 | 46 | 27 | 11 |
| 06_01 | 34 | 38 | 15 | 7 |
| 06_02 | 37 | 42 | 7 | 4 |
| 06_03 | 30 | 35 | 12 | 6 |
| 06_04 | 34 | 45 | 14 | 6 |
| 06_05 | 34 | 38 | 19 | 7 |
| 06_06 | 29 | 33 | 13 | 5 |
| 06_07 | 39 | 31 | 4 | 1 |
| 07_01 | 37 | 48 | 21 | 7 |
| 07_02 | 30 | 34 | 12 | 4 |
| 07_03 | 40 | 56 | 25 | 17 |
| 07_04 | 34 | 29 | 13 | 4 |
| 07_05 | 33 | 30 | 8 | 5 |
| 08_01 | 35 | 44 | 14 | 5 |
| 08_02 | 44 | 38 | 11 | 2 |
| 08_03 | 41 | 45 | 14 | 8 |
| 08_04 | 36 | 35 | 2 | 1 |
| 08_05 | 34 | 36 | 12 | 4 |
| 09_01 | 34 | 34 | 10 | 5 |
| 09_02 | 35 | 33 | 13 | 6 |
| 10_01 | 36 | 39 | 12 | 8 |
