# Geração final v3, loop diagnostico: banco de questões

Mecanismo: retroalimentação sem memória (melhor configuração da ablação v3), datasets externos e convertidas do dataset de múltipla escolha em metade das chamadas. 40 documentos, 1450 blocos foco, visitados até saturar (teto de 6 visitas), 4192 chamadas do gerador.

Válida = aprovada pelo auditor v23, gabarito de até 20 palavras e totalmente sustentada pelos blocos. Única = uma por grupo de questões equivalentes (deduplicação calibrada entre as válidas).

| Etapa | Questões | % das geradas |
|---|---|---|
| Geradas | 10396 | 100% |
| Aprovadas pelo auditor | 5529 | 53.2% |
| Válidas | 3369 | 32.4% |
| Válidas únicas (banco) | 996 | 9.6% |

## Por visita

| Visita | Geradas | Válidas | Únicas |
|---|---|---|---|
| 1 | 3491 | 1034 (29.6%) | 360 |
| 2 | 3515 | 1034 (29.4%) | 350 |
| 3 | 1614 | 608 (37.7%) | 133 |
| 4 | 1013 | 383 (37.8%) | 83 |
| 5 | 491 | 184 (37.5%) | 42 |
| 6 | 272 | 126 (46.3%) | 28 |

## Com e sem as convertidas do dataset de múltipla escolha

- Com: 1725 válidas de 5235 (33.0%).
- Sem: 1644 válidas de 5161 (31.9%).

## Tipos (únicas)

- diagnostico: 996

## Motivos de reprovação do auditor

- atalho: 4189
- varias_respostas: 963
- fora_da_fonte: 52
- depende_do_documento: 26
- nao_unico: 8
- bloqueio: 1

## Por documento

| Documento | Blocos | Geradas | Válidas | Únicas |
|---|---|---|---|---|
| 01_01 | 33 | 198 | 24 | 11 |
| 02_01 | 35 | 277 | 82 | 24 |
| 02_02 | 46 | 376 | 190 | 45 |
| 02_03 | 32 | 241 | 107 | 29 |
| 02_04 | 37 | 261 | 143 | 31 |
| 02_05 | 38 | 323 | 126 | 33 |
| 02_06 | 48 | 252 | 98 | 27 |
| 02_07 | 35 | 315 | 144 | 40 |
| 02_08 | 36 | 274 | 99 | 28 |
| 02_09 | 26 | 203 | 100 | 23 |
| 02_10 | 31 | 287 | 145 | 36 |
| 02_11 | 49 | 371 | 178 | 44 |
| 02_12 | 36 | 327 | 174 | 48 |
| 03_01 | 34 | 221 | 72 | 20 |
| 03_02 | 35 | 269 | 93 | 25 |
| 03_03 | 34 | 282 | 98 | 36 |
| 04_01 | 31 | 197 | 56 | 22 |
| 04_02 | 38 | 299 | 108 | 30 |
| 05_01 | 53 | 399 | 150 | 45 |
| 05_02 | 37 | 334 | 140 | 39 |
| 06_01 | 34 | 261 | 64 | 27 |
| 06_02 | 37 | 220 | 16 | 7 |
| 06_03 | 30 | 217 | 48 | 19 |
| 06_04 | 34 | 291 | 60 | 28 |
| 06_05 | 34 | 282 | 78 | 28 |
| 06_06 | 29 | 163 | 27 | 9 |
| 06_07 | 39 | 236 | 44 | 20 |
| 07_01 | 37 | 289 | 101 | 27 |
| 07_02 | 30 | 243 | 79 | 29 |
| 07_03 | 40 | 271 | 66 | 26 |
| 07_04 | 34 | 200 | 85 | 15 |
| 07_05 | 33 | 183 | 26 | 7 |
| 08_01 | 35 | 192 | 24 | 10 |
| 08_02 | 44 | 271 | 48 | 18 |
| 08_03 | 41 | 249 | 50 | 22 |
| 08_04 | 36 | 219 | 6 | 4 |
| 08_05 | 34 | 229 | 75 | 18 |
| 09_01 | 34 | 204 | 39 | 13 |
| 09_02 | 35 | 203 | 42 | 10 |
| 10_01 | 36 | 267 | 64 | 23 |
