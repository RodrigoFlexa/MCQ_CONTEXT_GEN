# Geração final v3: loops

Cada loop roda sobre os mesmos contextos e entra na mesma deduplicação da geração principal; "únicas" são as válidas que não são equivalentes a nenhuma válida anterior do documento, de qualquer origem.

| Loop | Chamadas | Geradas | Válidas | % válidas | Únicas |
|---|---|---|---|---|---|
| retro_sem_memoria | 9981 | 35634 | 15185 | 42.6% | 2892 |
| loop_composta | 1457 | 1761 | 779 | 44.2% | 321 |
| loop_conceito | 3831 | 9129 | 3252 | 35.6% | 532 |
| loop_consequencia | 4291 | 10328 | 4717 | 45.7% | 937 |
| loop_diagnostico | 4192 | 10396 | 3369 | 32.4% | 996 |
| loop_gestao | 237 | 596 | 69 | 11.6% | 17 |
| loop_manual | 12 | 23 | 4 | 17.4% | 3 |
| loop_mecanismo | 4200 | 9256 | 4685 | 50.6% | 881 |
| loop_reparo | 10596 | 20061 | 3678 | 18.3% | 1593 |

Únicas no total: 8172.

Tipos (únicas, todas as origens): diagnostico 1787, procedimento 1506, decisao 1441, mecanismo 1289, consequencia 1243, conceito 906.
