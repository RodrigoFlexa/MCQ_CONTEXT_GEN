# Banco PetroQuest v3 (PROVISÓRIO)

7806 questões, uma por conhecimento, de 8150 grupos de válidas equivalentes da geração final v3 e dos loops (auditor v23, gabarito de até 20 palavras e totalmente sustentado, deduplicação única). Todas foram avaliadas pelos modelos e revisadas uma a uma; quando o representante de um grupo caiu, o próximo equivalente foi tentado (998 questões do banco são substitutas).

Grupos sem nenhum representante válido: 342. Pendências: 2 sem revisão, 0 reprovadas aguardando o substituto, 0 válidas sem deduplicação. Vereditos corrigidos pela revisão: 417.

## Poda

| Regra | Motivo | Questões |
|---|---|---|
| R11 | verificação: conjunto de respostas aberto, gabarito abstrato ou dependente do documento | 0 |
| R12 | verificação: gabarito incorreto ou discutível | 0 |
| R13 | verificação: a reescrita não passou no auditor ou na sustentação | 428 |
| R2 | o gabarito já está no enunciado | 57 |
| R3 | forma "por que X não basta/garante" | 0 |
| R5 | revisão: outra resposta também é correta | 710 |
| R6 | revisão: gabarito vago | 6 |
| R7 | revisão: depende do documento | 0 |
| R9 | o enunciado precisa do documento | 141 |
| R10 | revisão: trivial (resposta no enunciado ou por bom senso) | 0 |
| R14 | a revisão não devolveu resposta válida em execuções seguidas | 0 |

## Composição

Por tipo: {'diagnostico': 1607, 'procedimento': 1499, 'decisao': 1404, 'consequencia': 1202, 'mecanismo': 1181, 'conceito': 913}.

Por origem: {'retro_sem_memoria': 2929, 'loop_reparo': 1429, 'loop_consequencia': 921, 'loop_diagnostico': 852, 'loop_mecanismo': 792, 'loop_conceito': 552, 'loop_composta': 314, 'loop_gestao': 16, 'loop_manual': 1}.

Simples e compostas: {'simples': 7492, 'composta': 314}. Consertadas (vindas de uma reprovada): 1429.

Com evidência rotulada (blocos e trechos que sustentam o gabarito, gabarito de recuperação para avaliar RAG e memória): 7806; com evidência em 2 blocos ou mais: 2177.

Por área: {'Produção e Processo (Medição Fiscal e Sistema de Alívio)': 2917, 'Segurança Operacional, SGSO, Sistemas de Segurança e Gestão de Riscos': 1016, 'Manutenção, Inspeção e Integridade de Ativos': 862, 'Segurança Ocupacional, Saúde e Meio Ambiente': 769, 'Sistemas de Lastro, Estabilidade, Ancoragem e Posicionamento, Offloading e Tanques de Carga': 647, 'Utilidades, geração de energia e sistemas auxiliares': 586, 'Operações submarinas, poços, risers e equipamentos submarinos': 432, 'Logística, Suprimentos e Movimentação de Cargas': 285, 'Descomissionamento e Gestão do Ciclo de Vida da Unidade': 183, 'Gestão do Desempenho Empresarial (KPI)': 109}.

Por documento: {'01_01': 109, '02_01': 241, '02_02': 279, '02_03': 187, '02_04': 226, '02_05': 191, '02_06': 280, '02_07': 240, '02_08': 231, '02_09': 196, '02_10': 236, '02_11': 349, '02_12': 261, '03_01': 184, '03_02': 222, '03_03': 241, '04_01': 180, '04_02': 252, '05_01': 336, '05_02': 250, '06_01': 164, '06_02': 123, '06_03': 141, '06_04': 166, '06_05': 165, '06_06': 111, '06_07': 146, '07_01': 219, '07_02': 132, '07_03': 210, '07_04': 195, '07_05': 106, '08_01': 121, '08_02': 202, '08_03': 187, '08_04': 82, '08_05': 177, '09_01': 123, '09_02': 162, '10_01': 183}.

## Modelos (resposta de até 20 palavras)

| Modelo | Sem contexto | Com contexto | Ganho com contexto |
|---|---|---|---|
| GPT-4.1 Mini | 28.7% | 71.8% | 43.1 |
| GPT-4.1 | 48.9% | 85.4% | 36.5 |
| GPT-5 mini | 55.5% | 82.8% | 27.3 |
| GPT-5 | 77.7% | 96.5% | 18.8 |
| GPT-5.4 (referência) | 81.5% | 98.2% | 16.7 |

## Dificuldade e forma

Estratos (4 modelos independentes, sem contexto): fácil 18.8%, média 58.9%, difícil 7.9%, muito difícil 14.4%.

Difícil para o GPT-5 por tipo: {'conceito': 17.7, 'consequencia': 25.6, 'decisao': 23.1, 'diagnostico': 18.3, 'mecanismo': 18.0, 'procedimento': 29.0}.

Palavras na pergunta: 33.6; no gabarito: 5.5; perguntas que abrem com "Em um/Num": 5.3%.

## Verificação final

Questões verificadas: 8796 (7 bloqueadas pelo filtro do provedor); 0 representantes ainda sem verificação.

Gabarito: {'correto': 8284, 'discutivel': 498, 'incorreto': 7}. Fontes externas: {'sem_evidencia': 4710, 'confirma': 4049, 'contradiz': 30}.

Decisões: {'reescrever': 901, 'manter': 7081, 'aceitar': 799, 'descartar': 8}. Reescritas: 439 aprovadas pelo auditor e pela sustentação, 462 reprovadas.

No banco: 748 com mais de uma resposta aceita (1 exigem todos os itens), 7797 com sinônimos, 373 reescritas, 424 resgatadas de "outra resposta também correta". A dificuldade usa os vereditos refeitos contra o gabarito final.
