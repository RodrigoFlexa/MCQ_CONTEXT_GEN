# Geração final v3, loop gestao: banco de questões

Mecanismo: retroalimentação sem memória (melhor configuração da ablação v3), datasets externos e convertidas do dataset de múltipla escolha em metade das chamadas. 2 documentos, 69 blocos foco, visitados até saturar (teto de 12 visitas), 237 chamadas do gerador.

Válida = aprovada pelo auditor v23, gabarito de até 20 palavras e totalmente sustentada pelos blocos. Única = uma por grupo de questões equivalentes (deduplicação calibrada entre as válidas).

| Etapa | Questões | % das geradas |
|---|---|---|
| Geradas | 596 | 100% |
| Aprovadas pelo auditor | 74 | 12.4% |
| Válidas | 69 | 11.6% |
| Válidas únicas (banco) | 17 | 2.9% |

## Por visita

| Visita | Geradas | Válidas | Únicas |
|---|---|---|---|
| 1 | 173 | 22 (12.7%) | 7 |
| 2 | 171 | 20 (11.7%) | 5 |
| 3 | 175 | 21 (12.0%) | 3 |
| 4 | 40 | 2 (5.0%) | 0 |
| 5 | 20 | 2 (10.0%) | 0 |
| 6 | 9 | 1 (11.1%) | 1 |
| 7 | 2 | 1 (50.0%) | 1 |
| 8 | 2 | 0 (0.0%) | 0 |
| 9 | 2 | 0 (0.0%) | 0 |
| 10 | 2 | 0 (0.0%) | 0 |

## Com e sem as convertidas do dataset de múltipla escolha

- Com: 40 válidas de 299 (13.4%).
- Sem: 29 válidas de 297 (9.8%).

## Tipos (únicas)

- conceito: 8
- diagnostico: 6
- consequencia: 2
- procedimento: 1

## Motivos de reprovação do auditor

- atalho: 501
- depende_do_documento: 61
- varias_respostas: 56
- fora_da_fonte: 9
- nao_unico: 2

## Por documento

| Documento | Blocos | Geradas | Válidas | Únicas |
|---|---|---|---|---|
| 01_01 | 33 | 307 | 45 | 9 |
| 08_04 | 36 | 289 | 24 | 8 |
