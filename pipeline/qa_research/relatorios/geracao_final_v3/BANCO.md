# Geração final v3: banco de questões

Mecanismo: retroalimentação sem memória (melhor configuração da ablação v3), datasets externos e convertidas do dataset de múltipla escolha em metade das chamadas. 40 documentos, 1450 blocos foco, visitados até saturar (teto de 10 visitas), 9981 chamadas do gerador.

Válida = aprovada pelo auditor v23, gabarito de até 20 palavras e totalmente sustentada pelos blocos. Única = uma por grupo de questões equivalentes (deduplicação calibrada entre as válidas).

| Etapa | Questões | % das geradas |
|---|---|---|
| Geradas | 35634 | 100% |
| Aprovadas pelo auditor | 17075 | 47.9% |
| Válidas | 15185 | 42.6% |
| Válidas únicas (banco) | 2892 | 8.1% |

## Por visita

| Visita | Geradas | Válidas | Únicas |
|---|---|---|---|
| 1 | 5221 | 1980 (37.9%) | 657 |
| 2 | 5154 | 2071 (40.2%) | 482 |
| 3 | 5132 | 2041 (39.8%) | 401 |
| 4 | 4552 | 1904 (41.8%) | 316 |
| 5 | 3890 | 1746 (44.9%) | 293 |
| 6 | 3297 | 1488 (45.1%) | 236 |
| 7 | 2731 | 1278 (46.8%) | 188 |
| 8 | 2295 | 1070 (46.6%) | 147 |
| 9 | 1876 | 872 (46.5%) | 91 |
| 10 | 1486 | 735 (49.5%) | 81 |

## Com e sem as convertidas do dataset de múltipla escolha

- Com: 7541 válidas de 17859 (42.2%).
- Sem: 7644 válidas de 17775 (43.0%).

## Tipos (únicas)

- procedimento: 1175
- decisao: 1024
- diagnostico: 276
- mecanismo: 198
- conceito: 121
- consequencia: 98

## Motivos de reprovação do auditor

- atalho: 16516
- varias_respostas: 2756
- depende_do_documento: 595
- nao_unico: 227
- fora_da_fonte: 79
- bloqueio: 4

## Por documento

| Documento | Blocos | Geradas | Válidas | Únicas |
|---|---|---|---|---|
| 01_01 | 33 | 547 | 80 | 24 |
| 02_01 | 35 | 1037 | 441 | 89 |
| 02_02 | 46 | 1234 | 666 | 95 |
| 02_03 | 32 | 867 | 471 | 75 |
| 02_04 | 37 | 970 | 571 | 87 |
| 02_05 | 38 | 950 | 457 | 72 |
| 02_06 | 48 | 1069 | 460 | 102 |
| 02_07 | 35 | 955 | 535 | 72 |
| 02_08 | 36 | 956 | 460 | 85 |
| 02_09 | 26 | 784 | 391 | 74 |
| 02_10 | 31 | 891 | 532 | 86 |
| 02_11 | 49 | 1366 | 855 | 128 |
| 02_12 | 36 | 1038 | 601 | 93 |
| 03_01 | 34 | 936 | 454 | 83 |
| 03_02 | 35 | 900 | 452 | 79 |
| 03_03 | 34 | 891 | 396 | 89 |
| 04_01 | 31 | 908 | 413 | 69 |
| 04_02 | 38 | 1092 | 516 | 94 |
| 05_01 | 53 | 1394 | 676 | 121 |
| 05_02 | 37 | 1046 | 502 | 89 |
| 06_01 | 34 | 873 | 361 | 58 |
| 06_02 | 37 | 788 | 202 | 61 |
| 06_03 | 30 | 740 | 183 | 57 |
| 06_04 | 34 | 852 | 267 | 64 |
| 06_05 | 34 | 765 | 322 | 38 |
| 06_06 | 29 | 593 | 167 | 49 |
| 06_07 | 39 | 827 | 258 | 58 |
| 07_01 | 37 | 939 | 443 | 68 |
| 07_02 | 30 | 668 | 214 | 36 |
| 07_03 | 40 | 878 | 276 | 71 |
| 07_04 | 34 | 792 | 405 | 76 |
| 07_05 | 33 | 626 | 173 | 36 |
| 08_01 | 35 | 717 | 194 | 49 |
| 08_02 | 44 | 1082 | 417 | 87 |
| 08_03 | 41 | 926 | 241 | 80 |
| 08_04 | 36 | 655 | 79 | 31 |
| 08_05 | 34 | 746 | 260 | 66 |
| 09_01 | 34 | 677 | 220 | 56 |
| 09_02 | 35 | 809 | 294 | 65 |
| 10_01 | 36 | 850 | 280 | 80 |
