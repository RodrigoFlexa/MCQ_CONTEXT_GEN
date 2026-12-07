# Banco PetroQuest v3 (PROVISÓRIO)

7418 questões, uma por conhecimento, de 8150 grupos de válidas equivalentes da geração final v3 e dos loops (auditor v23, gabarito de até 20 palavras e totalmente sustentado, deduplicação única). Todas foram avaliadas pelos modelos e revisadas uma a uma; quando o representante de um grupo caiu, o próximo equivalente foi tentado (727 questões do banco são substitutas).

Grupos sem nenhum representante válido: 730. Pendências: 2 sem revisão, 0 reprovadas aguardando o substituto, 0 válidas sem deduplicação. Vereditos corrigidos pela revisão: 409.

## Poda

| Regra | Motivo | Questões |
|---|---|---|
| R11 | verificação: conjunto de respostas aberto, gabarito abstrato ou dependente do documento | 0 |
| R12 | verificação: gabarito incorreto ou discutível | 0 |
| R13 | verificação: a reescrita não passou no auditor ou na sustentação | 0 |
| R2 | o gabarito já está no enunciado | 49 |
| R3 | forma "por que X não basta/garante" | 0 |
| R5 | revisão: outra resposta também é correta | 1573 |
| R6 | revisão: gabarito vago | 5 |
| R7 | revisão: depende do documento | 0 |
| R9 | o enunciado precisa do documento | 137 |
| R10 | revisão: trivial (resposta no enunciado ou por bom senso) | 0 |
| R14 | a revisão não devolveu resposta válida em execuções seguidas | 0 |

## Composição

Por tipo: {'diagnostico': 1536, 'procedimento': 1425, 'decisao': 1345, 'mecanismo': 1134, 'consequencia': 1113, 'conceito': 865}.

Por origem: {'retro_sem_memoria': 2811, 'loop_reparo': 1329, 'loop_consequencia': 849, 'loop_diagnostico': 821, 'loop_mecanismo': 768, 'loop_conceito': 526, 'loop_composta': 300, 'loop_gestao': 14}.

Simples e compostas: {'simples': 7118, 'composta': 300}. Consertadas (vindas de uma reprovada): 1329.

Com evidência rotulada (blocos e trechos que sustentam o gabarito, gabarito de recuperação para avaliar RAG e memória): 7418; com evidência em 2 blocos ou mais: 2088.

Por área: {'Produção e Processo (Medição Fiscal e Sistema de Alívio)': 2776, 'Segurança Operacional, SGSO, Sistemas de Segurança e Gestão de Riscos': 952, 'Manutenção, Inspeção e Integridade de Ativos': 814, 'Segurança Ocupacional, Saúde e Meio Ambiente': 735, 'Sistemas de Lastro, Estabilidade, Ancoragem e Posicionamento, Offloading e Tanques de Carga': 614, 'Utilidades, geração de energia e sistemas auxiliares': 568, 'Operações submarinas, poços, risers e equipamentos submarinos': 419, 'Logística, Suprimentos e Movimentação de Cargas': 267, 'Descomissionamento e Gestão do Ciclo de Vida da Unidade': 173, 'Gestão do Desempenho Empresarial (KPI)': 100}.

Por documento: {'01_01': 100, '02_01': 231, '02_02': 267, '02_03': 175, '02_04': 212, '02_05': 188, '02_06': 257, '02_07': 226, '02_08': 217, '02_09': 188, '02_10': 226, '02_11': 333, '02_12': 256, '03_01': 180, '03_02': 208, '03_03': 226, '04_01': 179, '04_02': 240, '05_01': 326, '05_02': 242, '06_01': 160, '06_02': 106, '06_03': 133, '06_04': 154, '06_05': 158, '06_06': 106, '06_07': 135, '07_01': 208, '07_02': 125, '07_03': 197, '07_04': 184, '07_05': 100, '08_01': 115, '08_02': 198, '08_03': 182, '08_04': 70, '08_05': 170, '09_01': 113, '09_02': 154, '10_01': 173}.

## Modelos (resposta de até 20 palavras)

| Modelo | Sem contexto | Com contexto | Ganho com contexto |
|---|---|---|---|
| GPT-4.1 Mini | 39.4% | 76.3% | 36.9 |
| GPT-4.1 | 57.6% | 87.0% | 29.4 |
| GPT-5 mini | 63.0% | 85.7% | 22.7 |
| GPT-5 | 79.9% | 96.5% | 16.6 |
| GPT-5.4 (referência) | 82.4% | 98.5% | 16.1 |

## Dificuldade e forma

Estratos (4 modelos independentes, sem contexto): fácil 27.7%, média 52.1%, difícil 8.7%, muito difícil 11.3%.

Difícil para o GPT-5 por tipo: {'conceito': 15.5, 'consequencia': 25.7, 'decisao': 20.1, 'diagnostico': 15.8, 'mecanismo': 15.0, 'procedimento': 26.9}.

Palavras na pergunta: 33.5; no gabarito: 4.7; perguntas que abrem com "Em um/Num": 4.3%.
