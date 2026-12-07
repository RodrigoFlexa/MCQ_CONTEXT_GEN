# Acurácia dos modelos sem contexto

Atualizado em 2026-12-03T05:21:55.288459+00:00. Questões prontas: 14840 em 40 tópicos. Juiz: `gpt-5-4-petrobras:medium`. GPT-4.1 Nano/Mini/Full, sem effort; até 100 palavras. Juiz GPT-5.4 medium; braços open/closed-book.
Acurácia = % de respostas corretas; "com parcial" conta a parcial como meio acerto.

## Geral

| Modelo | julgadas | acurácia (%) | com parcial (%) | corretas | parciais |
|---|---|---|---|---|---|
| gpt-5-4 | 14834 | **90.5** | 93.3 | 13419 | 854 |
| gpt-5 | 14836 | **87.1** | 90.6 | 12926 | 1024 |
| gpt-5-mini | 14826 | **73.4** | 79.5 | 10876 | 1822 |
| gpt-4-1 | 14840 | **71.3** | 78.6 | 10577 | 2183 |
| gpt-4-1-mini | 14833 | **57.9** | 67.3 | 8581 | 2798 |

## Por tipo de questão (acurácia %, julgadas entre parênteses)

| Tipo | questões | gpt-4-1-mini | gpt-4-1 | gpt-5-mini | gpt-5 | gpt-5-4 |
|---|---|---|---|---|---|---|
| conceito | 1730 | 63.0 (1728) | 75.6 (1730) | 79.1 (1728) | 90.9 (1730) | 91.7 (1729) |
| mecanismo | 2268 | 60.2 (2264) | 74.0 (2268) | 77.4 (2262) | 89.6 (2266) | 93.5 (2267) |
| consequencia | 2228 | 54.3 (2227) | 68.3 (2228) | 70.1 (2222) | 83.2 (2228) | 88.2 (2228) |
| diagnostico | 3072 | 54.6 (3072) | 70.9 (3072) | 73.8 (3072) | 89.3 (3071) | 93.0 (3071) |
| decisao | 2690 | 60.3 (2690) | 73.2 (2690) | 73.6 (2690) | 87.5 (2689) | 90.8 (2689) |
| procedimento | 2852 | 56.8 (2852) | 67.4 (2852) | 68.5 (2852) | 83.3 (2852) | 86.0 (2850) |

## Por composição (acurácia %)

| Composição | gpt-4-1-mini | gpt-4-1 | gpt-5-mini | gpt-5 | gpt-5-4 |
|---|---|---|---|---|---|
| simples | 58.2 (14233) | 71.6 (14240) | 73.7 (14226) | 87.5 (14237) | 90.7 (14234) |
| composta | 49.8 (600) | 64.0 (600) | 66.0 (600) | 78.8 (599) | 85.8 (600) |

## Cobertura

| Modelo | Total | Com nota | Sem nota | Cobertura (%) |
|---|---:|---:|---:|---:|
| gpt-4-1-mini | 14840 | 14833 | 7 | 100.0 |
| gpt-4-1 | 14840 | 14840 | 0 | 100.0 |
| gpt-5-mini | 14840 | 14826 | 14 | 99.9 |
| gpt-5 | 14840 | 14836 | 4 | 100.0 |
| gpt-5-4 | 14840 | 14834 | 6 | 100.0 |

Bloqueios terminais sem nota; excluídos da acurácia, reportados na cobertura.

## Por condição

| Condição | Modelo | Com nota | Corretas | Parciais | Incorretas | Sem nota | Acurácia (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| closed_book | gpt-4-1-mini | 7415 | 2922 | 1926 | 2567 | 5 | 39.41 |
| closed_book | gpt-4-1 | 7420 | 4120 | 1613 | 1687 | 0 | 55.53 |
| closed_book | gpt-5-mini | 7416 | 4518 | 1258 | 1640 | 4 | 60.92 |
| closed_book | gpt-5 | 7419 | 5770 | 848 | 801 | 1 | 77.77 |
| closed_book | gpt-5-4 | 7414 | 6116 | 765 | 533 | 6 | 82.49 |
| open_book | gpt-4-1-mini | 7418 | 5659 | 872 | 887 | 2 | 76.29 |
| open_book | gpt-4-1 | 7420 | 6457 | 570 | 393 | 0 | 87.02 |
| open_book | gpt-5-mini | 7410 | 6358 | 564 | 488 | 10 | 85.80 |
| open_book | gpt-5 | 7417 | 7156 | 176 | 85 | 3 | 96.48 |
| open_book | gpt-5-4 | 7420 | 7303 | 89 | 28 | 0 | 98.42 |
