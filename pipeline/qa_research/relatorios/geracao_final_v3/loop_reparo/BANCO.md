# Geração final v3, loop reparo: banco de questões

Mecanismo: retroalimentação sem memória (melhor configuração da ablação v3), datasets externos e convertidas do dataset de múltipla escolha em metade das chamadas. 40 documentos, 1450 blocos foco, visitados até saturar (teto de 14 visitas), 10596 chamadas do gerador.

Válida = aprovada pelo auditor v23, gabarito de até 20 palavras e totalmente sustentada pelos blocos. Única = uma por grupo de questões equivalentes (deduplicação calibrada entre as válidas).

| Etapa | Questões | % das geradas |
|---|---|---|
| Geradas | 20061 | 100% |
| Aprovadas pelo auditor | 4870 | 24.3% |
| Válidas | 3678 | 18.3% |
| Válidas únicas (banco) | 1593 | 7.9% |

## Por visita

| Visita | Geradas | Válidas | Únicas |
|---|---|---|---|
| 1 | 4332 | 803 (18.5%) | 374 |
| 2 | 3374 | 604 (17.9%) | 238 |
| 3 | 2931 | 583 (19.9%) | 220 |
| 4 | 2708 | 533 (19.7%) | 229 |
| 5 | 2263 | 405 (17.9%) | 155 |
| 6 | 1800 | 322 (17.9%) | 153 |
| 7 | 1277 | 222 (17.4%) | 107 |
| 8 | 708 | 116 (16.4%) | 64 |
| 9 | 379 | 51 (13.5%) | 30 |
| 10 | 189 | 22 (11.6%) | 11 |
| 11 | 73 | 9 (12.3%) | 6 |
| 12 | 22 | 6 (27.3%) | 4 |
| 13 | 4 | 2 (50.0%) | 2 |
| 14 | 1 | 0 (0.0%) | 0 |

## Com e sem as convertidas do dataset de múltipla escolha

- Com: 1876 válidas de 10033 (18.7%).
- Sem: 1802 válidas de 10028 (18.0%).

## Tipos (únicas)

- diagnostico: 400
- decisao: 306
- procedimento: 267
- conceito: 245
- mecanismo: 198
- consequencia: 177

## Motivos de reprovação do auditor

- atalho: 14250
- varias_respostas: 1683
- nao_unico: 299
- depende_do_documento: 294
- fora_da_fonte: 95
- bloqueio: 1

## Por documento

| Documento | Blocos | Geradas | Válidas | Únicas |
|---|---|---|---|---|
| 01_01 | 33 | 796 | 62 | 39 |
| 02_01 | 35 | 472 | 118 | 44 |
| 02_02 | 46 | 462 | 144 | 50 |
| 02_03 | 32 | 274 | 66 | 27 |
| 02_04 | 37 | 320 | 122 | 41 |
| 02_05 | 38 | 475 | 114 | 34 |
| 02_06 | 48 | 594 | 116 | 60 |
| 02_07 | 35 | 343 | 108 | 30 |
| 02_08 | 36 | 402 | 114 | 43 |
| 02_09 | 26 | 227 | 74 | 33 |
| 02_10 | 31 | 226 | 89 | 31 |
| 02_11 | 49 | 352 | 128 | 45 |
| 02_12 | 36 | 319 | 115 | 41 |
| 03_01 | 34 | 357 | 75 | 29 |
| 03_02 | 35 | 419 | 97 | 44 |
| 03_03 | 34 | 482 | 130 | 48 |
| 04_01 | 31 | 415 | 113 | 41 |
| 04_02 | 38 | 381 | 97 | 47 |
| 05_01 | 53 | 610 | 170 | 72 |
| 05_02 | 37 | 515 | 153 | 56 |
| 06_01 | 34 | 559 | 72 | 30 |
| 06_02 | 37 | 695 | 51 | 36 |
| 06_03 | 30 | 444 | 60 | 34 |
| 06_04 | 34 | 591 | 60 | 33 |
| 06_05 | 34 | 579 | 141 | 47 |
| 06_06 | 29 | 485 | 40 | 20 |
| 06_07 | 39 | 563 | 71 | 38 |
| 07_01 | 37 | 445 | 113 | 47 |
| 07_02 | 30 | 554 | 78 | 35 |
| 07_03 | 40 | 717 | 92 | 55 |
| 07_04 | 34 | 395 | 94 | 47 |
| 07_05 | 33 | 585 | 82 | 35 |
| 08_01 | 35 | 702 | 48 | 32 |
| 08_02 | 44 | 665 | 93 | 48 |
| 08_03 | 41 | 707 | 76 | 44 |
| 08_04 | 36 | 900 | 38 | 25 |
| 08_05 | 34 | 461 | 70 | 29 |
| 09_01 | 34 | 536 | 36 | 20 |
| 09_02 | 35 | 511 | 84 | 40 |
| 10_01 | 36 | 526 | 74 | 43 |
