# Acurácia dos modelos sem contexto

Atualizado em 2026-12-11T08:27:54.397069+00:00. Questões prontas: 15616 em 40 tópicos. Juiz: `gpt-5-4-petrobras:medium`. GPT-4.1 Nano/Mini/Full, sem effort; até 100 palavras. Juiz GPT-5.4 medium; braços open/closed-book.
Acurácia = % de respostas corretas; "com parcial" conta a parcial como meio acerto.

## Geral

| Modelo | julgadas | acurácia (%) | com parcial (%) | corretas | parciais |
|---|---|---|---|---|---|
| gpt-5-4 | 15610 | **90.8** | 93.6 | 14175 | 885 |
| gpt-5 | 15612 | **87.2** | 90.8 | 13611 | 1133 |
| gpt-5-mini | 15602 | **73.9** | 80.1 | 11532 | 1942 |
| gpt-4-1 | 15616 | **71.8** | 79.2 | 11215 | 2312 |
| gpt-4-1-mini | 15609 | **58.4** | 67.9 | 9113 | 2968 |

## Por tipo de questão (acurácia %, julgadas entre parênteses)

| Tipo | questões | gpt-4-1-mini | gpt-4-1 | gpt-5-mini | gpt-5 | gpt-5-4 |
|---|---|---|---|---|---|---|
| conceito | 1826 | 63.4 (1824) | 76.1 (1826) | 80.0 (1824) | 91.6 (1825) | 92.2 (1825) |
| mecanismo | 2362 | 61.0 (2358) | 74.8 (2362) | 77.7 (2356) | 89.8 (2360) | 93.9 (2361) |
| consequencia | 2406 | 55.3 (2405) | 69.1 (2406) | 70.3 (2400) | 83.2 (2406) | 88.4 (2406) |
| diagnostico | 3214 | 55.8 (3214) | 71.6 (3214) | 74.7 (3214) | 89.1 (3214) | 93.4 (3213) |
| decisao | 2808 | 60.2 (2808) | 73.2 (2808) | 74.1 (2808) | 87.4 (2807) | 90.9 (2807) |
| procedimento | 3000 | 56.9 (3000) | 68.0 (3000) | 69.2 (3000) | 83.4 (3000) | 86.6 (2998) |

## Por composição (acurácia %)

| Composição | gpt-4-1-mini | gpt-4-1 | gpt-5-mini | gpt-5 | gpt-5-4 |
|---|---|---|---|---|---|
| simples | 58.7 (14981) | 72.1 (14988) | 74.2 (14974) | 87.5 (14984) | 90.9 (14982) |
| composta | 51.8 (628) | 65.1 (628) | 68.2 (628) | 78.5 (628) | 87.4 (628) |

## Cobertura

| Modelo | Total | Com nota | Sem nota | Cobertura (%) |
|---|---:|---:|---:|---:|
| gpt-4-1-mini | 15616 | 15609 | 7 | 100.0 |
| gpt-4-1 | 15616 | 15616 | 0 | 100.0 |
| gpt-5-mini | 15616 | 15602 | 14 | 99.9 |
| gpt-5 | 15616 | 15612 | 4 | 100.0 |
| gpt-5-4 | 15616 | 15610 | 6 | 100.0 |

Bloqueios terminais sem nota; excluídos da acurácia, reportados na cobertura.

## Por condição

| Condição | Modelo | Com nota | Corretas | Parciais | Incorretas | Sem nota | Acurácia (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| closed_book | gpt-4-1-mini | 7803 | 3119 | 2036 | 2648 | 5 | 39.97 |
| closed_book | gpt-4-1 | 7808 | 4390 | 1714 | 1704 | 0 | 56.22 |
| closed_book | gpt-5-mini | 7804 | 4805 | 1358 | 1641 | 4 | 61.57 |
| closed_book | gpt-5 | 7807 | 6088 | 935 | 784 | 1 | 77.98 |
| closed_book | gpt-5-4 | 7802 | 6489 | 790 | 523 | 6 | 83.17 |
| open_book | gpt-4-1-mini | 7806 | 5994 | 932 | 880 | 2 | 76.79 |
| open_book | gpt-4-1 | 7808 | 6825 | 598 | 385 | 0 | 87.41 |
| open_book | gpt-5-mini | 7798 | 6727 | 584 | 487 | 10 | 86.27 |
| open_book | gpt-5 | 7805 | 7523 | 198 | 84 | 3 | 96.39 |
| open_book | gpt-5-4 | 7808 | 7686 | 95 | 27 | 0 | 98.44 |
