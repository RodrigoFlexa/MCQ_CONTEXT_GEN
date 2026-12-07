# Geração final v3, loop conceito: banco de questões

Mecanismo: retroalimentação sem memória (melhor configuração da ablação v3), datasets externos e convertidas do dataset de múltipla escolha em metade das chamadas. 40 documentos, 1450 blocos foco, visitados até saturar (teto de 6 visitas), 3831 chamadas do gerador.

Válida = aprovada pelo auditor v23, gabarito de até 20 palavras e totalmente sustentada pelos blocos. Única = uma por grupo de questões equivalentes (deduplicação calibrada entre as válidas).

| Etapa | Questões | % das geradas |
|---|---|---|
| Geradas | 9129 | 100% |
| Aprovadas pelo auditor | 4002 | 43.8% |
| Válidas | 3252 | 35.6% |
| Válidas únicas (banco) | 532 | 5.8% |

## Por visita

| Visita | Geradas | Válidas | Únicas |
|---|---|---|---|
| 1 | 3425 | 1159 (33.8%) | 239 |
| 2 | 3331 | 1174 (35.2%) | 185 |
| 3 | 1261 | 478 (37.9%) | 66 |
| 4 | 722 | 280 (38.8%) | 28 |
| 5 | 269 | 117 (43.5%) | 10 |
| 6 | 121 | 44 (36.4%) | 4 |

## Com e sem as convertidas do dataset de múltipla escolha

- Com: 1598 válidas de 4620 (34.6%).
- Sem: 1654 válidas de 4509 (36.7%).

## Tipos (únicas)

- conceito: 532

## Motivos de reprovação do auditor

- atalho: 4728
- varias_respostas: 452
- depende_do_documento: 242
- fora_da_fonte: 94
- nao_unico: 3

## Por documento

| Documento | Blocos | Geradas | Válidas | Únicas |
|---|---|---|---|---|
| 01_01 | 33 | 215 | 49 | 15 |
| 02_01 | 35 | 251 | 105 | 24 |
| 02_02 | 46 | 283 | 136 | 14 |
| 02_03 | 32 | 181 | 76 | 11 |
| 02_04 | 37 | 248 | 132 | 13 |
| 02_05 | 38 | 224 | 87 | 10 |
| 02_06 | 48 | 304 | 115 | 24 |
| 02_07 | 35 | 244 | 104 | 18 |
| 02_08 | 36 | 191 | 69 | 12 |
| 02_09 | 26 | 163 | 53 | 10 |
| 02_10 | 31 | 201 | 79 | 10 |
| 02_11 | 49 | 334 | 175 | 22 |
| 02_12 | 36 | 233 | 120 | 14 |
| 03_01 | 34 | 202 | 73 | 11 |
| 03_02 | 35 | 266 | 119 | 16 |
| 03_03 | 34 | 245 | 104 | 10 |
| 04_01 | 31 | 226 | 87 | 14 |
| 04_02 | 38 | 241 | 83 | 17 |
| 05_01 | 53 | 325 | 115 | 16 |
| 05_02 | 37 | 242 | 82 | 11 |
| 06_01 | 34 | 204 | 55 | 8 |
| 06_02 | 37 | 200 | 42 | 7 |
| 06_03 | 30 | 178 | 35 | 11 |
| 06_04 | 34 | 229 | 84 | 13 |
| 06_05 | 34 | 259 | 86 | 16 |
| 06_06 | 29 | 152 | 39 | 7 |
| 06_07 | 39 | 226 | 59 | 16 |
| 07_01 | 37 | 285 | 125 | 16 |
| 07_02 | 30 | 168 | 40 | 8 |
| 07_03 | 40 | 303 | 106 | 21 |
| 07_04 | 34 | 206 | 94 | 11 |
| 07_05 | 33 | 175 | 42 | 6 |
| 08_01 | 35 | 188 | 33 | 9 |
| 08_02 | 44 | 256 | 73 | 14 |
| 08_03 | 41 | 224 | 60 | 15 |
| 08_04 | 36 | 188 | 27 | 6 |
| 08_05 | 34 | 232 | 89 | 17 |
| 09_01 | 34 | 184 | 59 | 9 |
| 09_02 | 35 | 206 | 61 | 16 |
| 10_01 | 36 | 247 | 80 | 14 |
