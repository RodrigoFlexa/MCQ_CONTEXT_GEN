# Geração final v3, loop consequencia: banco de questões

Mecanismo: retroalimentação sem memória (melhor configuração da ablação v3), datasets externos e convertidas do dataset de múltipla escolha em metade das chamadas. 40 documentos, 1450 blocos foco, visitados até saturar (teto de 6 visitas), 4291 chamadas do gerador.

Válida = aprovada pelo auditor v23, gabarito de até 20 palavras e totalmente sustentada pelos blocos. Única = uma por grupo de questões equivalentes (deduplicação calibrada entre as válidas).

| Etapa | Questões | % das geradas |
|---|---|---|
| Geradas | 10328 | 100% |
| Aprovadas pelo auditor | 5245 | 50.8% |
| Válidas | 4717 | 45.7% |
| Válidas únicas (banco) | 937 | 9.1% |

## Por visita

| Visita | Geradas | Válidas | Únicas |
|---|---|---|---|
| 1 | 3401 | 1461 (43.0%) | 345 |
| 2 | 3390 | 1443 (42.6%) | 282 |
| 3 | 1645 | 836 (50.8%) | 147 |
| 4 | 1044 | 538 (51.5%) | 95 |
| 5 | 534 | 280 (52.4%) | 46 |
| 6 | 314 | 159 (50.6%) | 22 |

## Com e sem as convertidas do dataset de múltipla escolha

- Com: 2377 válidas de 5183 (45.9%).
- Sem: 2340 válidas de 5145 (45.5%).

## Tipos (únicas)

- consequencia: 937

## Motivos de reprovação do auditor

- atalho: 4407
- varias_respostas: 988
- depende_do_documento: 139
- fora_da_fonte: 16
- nao_unico: 5

## Por documento

| Documento | Blocos | Geradas | Válidas | Únicas |
|---|---|---|---|---|
| 01_01 | 33 | 182 | 31 | 12 |
| 02_01 | 35 | 258 | 113 | 22 |
| 02_02 | 46 | 411 | 292 | 43 |
| 02_03 | 32 | 231 | 133 | 17 |
| 02_04 | 37 | 308 | 222 | 32 |
| 02_05 | 38 | 247 | 131 | 19 |
| 02_06 | 48 | 299 | 135 | 43 |
| 02_07 | 35 | 329 | 224 | 38 |
| 02_08 | 36 | 262 | 146 | 23 |
| 02_09 | 26 | 206 | 128 | 22 |
| 02_10 | 31 | 305 | 207 | 31 |
| 02_11 | 49 | 479 | 346 | 56 |
| 02_12 | 36 | 273 | 170 | 30 |
| 03_01 | 34 | 259 | 130 | 23 |
| 03_02 | 35 | 329 | 211 | 33 |
| 03_03 | 34 | 259 | 116 | 25 |
| 04_01 | 31 | 208 | 103 | 18 |
| 04_02 | 38 | 257 | 124 | 26 |
| 05_01 | 53 | 373 | 185 | 37 |
| 05_02 | 37 | 318 | 172 | 24 |
| 06_01 | 34 | 260 | 82 | 20 |
| 06_02 | 37 | 196 | 34 | 12 |
| 06_03 | 30 | 214 | 50 | 15 |
| 06_04 | 34 | 233 | 59 | 18 |
| 06_05 | 34 | 256 | 102 | 22 |
| 06_06 | 29 | 198 | 40 | 16 |
| 06_07 | 39 | 228 | 52 | 14 |
| 07_01 | 37 | 277 | 124 | 23 |
| 07_02 | 30 | 229 | 57 | 19 |
| 07_03 | 40 | 290 | 102 | 27 |
| 07_04 | 34 | 280 | 158 | 30 |
| 07_05 | 33 | 160 | 48 | 12 |
| 08_01 | 35 | 200 | 27 | 12 |
| 08_02 | 44 | 288 | 110 | 28 |
| 08_03 | 41 | 213 | 60 | 16 |
| 08_04 | 36 | 177 | 12 | 5 |
| 08_05 | 34 | 256 | 107 | 26 |
| 09_01 | 34 | 205 | 48 | 19 |
| 09_02 | 35 | 190 | 69 | 15 |
| 10_01 | 36 | 185 | 57 | 14 |
