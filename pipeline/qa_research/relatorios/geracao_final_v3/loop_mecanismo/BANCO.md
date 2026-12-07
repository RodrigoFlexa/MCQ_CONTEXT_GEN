# Geração final v3, loop mecanismo: banco de questões

Mecanismo: retroalimentação sem memória (melhor configuração da ablação v3), datasets externos e convertidas do dataset de múltipla escolha em metade das chamadas. 40 documentos, 1450 blocos foco, visitados até saturar (teto de 6 visitas), 4200 chamadas do gerador.

Válida = aprovada pelo auditor v23, gabarito de até 20 palavras e totalmente sustentada pelos blocos. Única = uma por grupo de questões equivalentes (deduplicação calibrada entre as válidas).

| Etapa | Questões | % das geradas |
|---|---|---|
| Geradas | 9256 | 100% |
| Aprovadas pelo auditor | 5744 | 62.1% |
| Válidas | 4685 | 50.6% |
| Válidas únicas (banco) | 881 | 9.5% |

## Por visita

| Visita | Geradas | Válidas | Únicas |
|---|---|---|---|
| 1 | 2989 | 1404 (47.0%) | 346 |
| 2 | 2917 | 1380 (47.3%) | 266 |
| 3 | 1522 | 837 (55.0%) | 128 |
| 4 | 988 | 553 (56.0%) | 68 |
| 5 | 527 | 323 (61.3%) | 49 |
| 6 | 313 | 188 (60.1%) | 24 |

## Com e sem as convertidas do dataset de múltipla escolha

- Com: 2299 válidas de 4650 (49.4%).
- Sem: 2386 válidas de 4606 (51.8%).

## Tipos (únicas)

- mecanismo: 881

## Motivos de reprovação do auditor

- atalho: 3152
- varias_respostas: 474
- fora_da_fonte: 35
- depende_do_documento: 11
- nao_unico: 4
- bloqueio: 1

## Por documento

| Documento | Blocos | Geradas | Válidas | Únicas |
|---|---|---|---|---|
| 01_01 | 33 | 125 | 19 | 5 |
| 02_01 | 35 | 249 | 131 | 29 |
| 02_02 | 46 | 377 | 254 | 35 |
| 02_03 | 32 | 227 | 157 | 25 |
| 02_04 | 37 | 251 | 182 | 17 |
| 02_05 | 38 | 233 | 124 | 24 |
| 02_06 | 48 | 259 | 125 | 27 |
| 02_07 | 35 | 291 | 186 | 36 |
| 02_08 | 36 | 304 | 191 | 36 |
| 02_09 | 26 | 211 | 151 | 29 |
| 02_10 | 31 | 282 | 211 | 38 |
| 02_11 | 49 | 432 | 311 | 52 |
| 02_12 | 36 | 297 | 172 | 35 |
| 03_01 | 34 | 225 | 106 | 19 |
| 03_02 | 35 | 276 | 157 | 28 |
| 03_03 | 34 | 289 | 154 | 31 |
| 04_01 | 31 | 207 | 103 | 20 |
| 04_02 | 38 | 290 | 164 | 34 |
| 05_01 | 53 | 430 | 207 | 39 |
| 05_02 | 37 | 277 | 164 | 25 |
| 06_01 | 34 | 241 | 104 | 24 |
| 06_02 | 37 | 143 | 22 | 9 |
| 06_03 | 30 | 167 | 45 | 8 |
| 06_04 | 34 | 149 | 54 | 10 |
| 06_05 | 34 | 243 | 94 | 12 |
| 06_06 | 29 | 110 | 47 | 9 |
| 06_07 | 39 | 149 | 51 | 9 |
| 07_01 | 37 | 332 | 186 | 38 |
| 07_02 | 30 | 206 | 89 | 11 |
| 07_03 | 40 | 222 | 60 | 10 |
| 07_04 | 34 | 185 | 122 | 20 |
| 07_05 | 33 | 171 | 53 | 14 |
| 08_01 | 35 | 146 | 32 | 10 |
| 08_02 | 44 | 198 | 66 | 20 |
| 08_03 | 41 | 172 | 47 | 14 |
| 08_04 | 36 | 168 | 12 | 7 |
| 08_05 | 34 | 210 | 124 | 25 |
| 09_01 | 34 | 126 | 47 | 7 |
| 09_02 | 35 | 205 | 85 | 23 |
| 10_01 | 36 | 181 | 76 | 17 |
