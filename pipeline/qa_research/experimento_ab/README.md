# Experimento A/B da geração de questões

Pergunta: os documentos refinados melhoram as questões? E o contexto de geração deve ser a janela de 3 blocos ou o
capítulo? Cada braço muda um fator só; o gerador é o v21 (`geracao_tipos/rodadas.py`), que produziu as 2.818 questões.

| Braço | Documento | Contexto do bloco foco | Inventário |
|---|---|---|---|
| A | antigo | janela de 3 blocos | novo |
| B | refinado | janela de 3 blocos | novo |
| C | antigo | capítulo inteiro | o de A (mesmo documento) |
| D | refinado | capítulo inteiro | o de B (mesmo documento) |

Documentos: 02_02, 03_03 e 07_01 (snapshot `relatorios/qa_continuo_v2/contextos`). Em todos os braços:
inventário e banco de exemplos começam vazios (nada herdado de rodadas anteriores), as compostas seguem o mesmo método
e a deduplicação é a incremental calibrada. O prompt de capítulo é o v18 com 5 trocas de texto, só na descrição do
contexto (`geracao.TROCAS_CAPITULO`).

## Etapas

0. **Calibração da deduplicação** (`calibracao.py`), com as 2.818 questões existentes: embeddings de pergunta +
   resposta (3-small e 3-large; E5 antigo como base), cosseno centrado, ~170 pares sorteados por faixa + pares que a
   deduplicação antiga já removeu, rótulo de referência (gpt-5.4 high) e juízes candidatos. Saem o embedding (maior
   AUC), o limiar de descarte automático (precisão 100% na amostra), o limiar do juiz (recall >= 95%) e o juiz mais
   barato com concordância >= 90%. Revisão humana opcional: preencha `rotulo_humano` em `pares_rotulados.csv`, salve
   como `rotulos_humanos.csv` e rode `calibrar --recalcular` (sem chamadas).
1. **Preparação** dos documentos na pasta do experimento, com hashes.
2. **Geração** dos quatro braços. Deduplicação incremental (`dedup.py`): cada questão aprovada é comparada com o banco
   do mesmo documento; acima do limiar automático é descartada, na faixa do juiz um modelo decide (e escolhe qual fica),
   abaixo entra. Uma decisão por arquivo.
3. **Avaliação** de cada braço com o protocolo do `benchmark_gap` (GPT-4.1 Nano/Mini/4.1, com e sem contexto, juiz
   gpt-5.4, sustentação por afirmação). O contexto é o mesmo critério em todos os braços: os capítulos inteiros tocados
   pelo contexto de geração. **Comparação** (`COMPARACAO.md`): por braço e efeitos com IC 95% por bootstrap.
4. **Sustentação** (depois de escolher o braço): sobre as mesmas questões do braço, cada gabarito aprovado passa pela
   auditoria de sustentação; se faltar suporte, o reparo recebe as afirmações sem suporte e devolve a resposta mínima
   sustentada (ou descarta só aquela questão). Gera o braço `<X>_sust`, avaliado e comparado com `<X>`.

5. **Saturação por foco** (depois de escolher o braço, desligada por padrão): o braço `<X>_sat` copia a 1ª rodada
   de `<X>` e volta a cada foco enquanto ele trouxer conhecimento novo. Em cada rodada extra, o gerador recebe as
   questões já geradas naquele foco; as novas passam por auditoria, refino e deduplicação incremental contra o banco
   do documento inteiro. Um foco fecha quando uma rodada não traz nenhuma questão aprovada e não redundante
   (`--paciencia`, padrão 1) ou ao atingir `--max-rodadas` visitas (padrão 5, incluindo a 1ª). Substituições na
   deduplicação não contam como conhecimento novo. `saturacao.json` traz a curva de conhecimentos novos por rodada
   e as visitas de cada foco; a comparação `<X>_sat` x `<X>` mostra o que as rodadas extras acrescentam e a
   sustentação das questões das rodadas extras.

## Gerador v22 (`v22.py`)

Refatoração feita a partir da revisão manual das questões do braço B. O fluxo é gerador → régua → auditor →
deduplicação, em rodadas por foco até saturar:

| Mudança | Defeito observado no B |
|---|---|
| O gerador entrega de 0 a 4 questões por foco, sem cota por tipo; zero é resposta válida | 126 de 126 chamadas devolveram exatamente 4 questões, inclusive quando o bloco não sustentava |
| O gerador vê os conhecimentos já aceitos no documento (focos em ondas de `--onda` focos distantes entre si) | 33% das aprovadas eram redundantes |
| Exclusões explícitas: nomes comerciais, nomenclatura de projeto, itens de lista, "por que X não garante Y" | Turbiscan, "dirty inert gas header", princípios tautológicos de gestão |
| Gabarito curto (até 15 palavras) e `explicacao` separada, fora da avaliação | Gabaritos compostos, "causa mais provável" sem suporte, acerto parcial |
| Auditor por questão, com o texto-fonte e 5 verificações binárias (sem documento, alternativa excluída, atalho, sustentação, elemento único) | Várias respostas plausíveis, atalhos aprovados, auditor sem acesso à fonte |
| Sem refinador: a correção é do próprio gerador, que recebe a questão recusada e o motivo, e a nova versão passa de novo por régua, auditor e deduplicação | O refinador descartava 1,2% e reescrevia o resto; 44% do banco final eram reescritas, avaliadas pelo mesmo auditor sem fonte |

Um foco fecha quando o gerador devolve zero questões, quando a visita não traz conhecimento novo aceito
(`--paciencia`) ou ao atingir `--max-rodadas` visitas. Exceção (segunda chance, uma vez por foco): uma visita sem
conhecimento novo, mas com questões recusadas pela régua ou pelo auditor, dá ao foco mais uma visita, em que o
gerador vê as recusas e os motivos. Uma composta recusada por qualidade ganha uma única segunda tentativa, com a
questão anterior e o motivo. Redundância e bloqueio de conteúdo não dão segunda chance. `resultado.json` traz
quanto a segunda chance rendeu (`segunda_chance`). Uma questão inválida nunca afeta as outras: régua e auditor
decidem questão por questão, e um foco com falha pendente só volta a abrir depois da retomada.

```bash
bash pipeline/qa_research/rodar_experimento_ab.sh v22 B    # cria B_v22, avalia e compara com B
```

O juiz da avaliação é o mesmo dos braços A a D, para que a comparação meça a geração. A comparação passa a
mostrar também a acurácia com parcial valendo 0,5.

## Gerador v23 (`v23.py`)

Mesmo fluxo da v22 (régua, auditor por questão, deduplicação, saturação, segunda chance), com o que a revisão manual
do B_v22 (107 questões), do banco antigo (amostra de 60) e do dataset de múltipla escolha (amostra de 44) mostrou:

| Mudança | Motivo |
|---|---|
| Exemplos fixos no prompt de sistema (`exemplos_v23.json`): 10 boas, com a resposta padrão de um generalista e o conhecimento que a exclui, e 9 ruins, cada uma com o defeito; cerca de 64% do prompt | O padrão de qualidade fica explícito; exemplos do mesmo documento são trocados por reservas |
| No máximo 2 exemplos de datasets externos ao pipeline (os 2 do dataset de múltipla escolha) | Convertidas para QA aberta, a maioria das MCQs tem gabarito em lista ou várias respostas |
| O gerador declara `resposta_padrao` e `por_que_nao`; a régua recusa padrão igual à resposta | Sem resposta atraente e errada, a questão é fácil |
| Proibidas eliminação (listar o que não mudou) e interpretação dada no enunciado; o sinal que separa a resposta certa exige conhecimento | 71% das recusas do B_v22 eram atalho, quase sempre por eliminação |
| Decisão também nas janelas; prioridade a decisão e procedimento; elemento técnico nomeado | São os tipos mais difíceis para os modelos e os mais úteis para quem está embarcado |
| Auditor v23: alternativa equivalente ou caso particular conta como excluída; eliminação e interpretação são atalho; "sem documento" julga o ofício, não o que o modelo sabe | Cerca de metade das recusas por "várias respostas" eram formulações equivalentes |

## Painel de dificuldade (`painel.py`)

Responde sem contexto, com o mesmo respondente e juiz, por GPT-5 mini e GPT-5.4 (esforço baixo) e junta aos
vereditos do GPT-4.1 Nano, Mini e 4.1. Estrato empírico por questão: fácil (todos acertam), média (o GPT-5.4 acerta),
difícil (o GPT-5.4 não acerta) e muito difícil (nenhum acerta). Saída em `avaliacao/<braço>/painel/` e linhas novas na
comparação (acurácia do painel, % difícil, % de decisão e procedimento).

## Banco antigo filtrado (`antigo.py`)

As 2156 questões da geração final com gabarito totalmente sustentado recebem um gabarito curto (mesmo conteúdo,
até 15 palavras, explicação à parte) e passam pelo auditor v23 com os blocos de origem. As aprovadas, no formato da
geração final, são avaliadas pelo benchmark_gap (mesmo protocolo do `benchmark_gap_full_v1`) e pelo painel.

```bash
bash pipeline/qa_research/rodar_experimento_ab.sh v23 B    # B_v23, avaliação, painel (B, B_v22, B_v23), comparação
bash pipeline/qa_research/rodar_experimento_ab.sh antigo   # filtro, benchmark_gap e painel do banco antigo
```

Uma trava fora da pasta do braço (`<experimento>/.travas/`) impede duas execuções no mesmo braço, mesmo que a pasta
seja apagada no meio de uma execução. Na v22 e na v23, as questões de uma unidade são auditadas em paralelo, com teto
de 2 x `--workers` auditorias simultâneas no total. O filtro do banco antigo usa 16 workers por padrão no script.

## Geração final v3 (`final_v3.py`)

Banco definitivo sobre os 40 contextos finais (`relatorios/contextos_finais_v1`, gerados por
`python -m pipeline.qa_research.refino.finalizar`). Usa a melhor configuração da ablação v3, a retroalimentação
sem memória (`retro_sem_memoria`): regras, janela de 3 blocos, datasets externos (Pirá, MMMLU PT-BR, ARC, QASC) e
exemplos julgados de outros documentos (4 boas e 4 ruins fixas, 10 boas totalmente válidas e 8 ruins com o defeito
por extenso por chamada). As 2 questões convertidas do dataset de múltipla escolha entram em metade das chamadas,
em xadrez por foco e visita. Todos os blocos são foco e cada um é visitado até saturar: depois de cada visita as
válidas são deduplicadas, e o foco só volta se a visita trouxe ao menos uma válida nova; ele fecha depois de
`--paciencia` visitas seguidas sem válida nova (padrão 3, teto `--visitas 10`). A 1ª execução, com paciência 1 e teto
8, fechou 450 dos 1450 focos já na 1ª visita, embora o rendimento ficasse perto de 0,5 válida única por chamada até a
8ª visita; retomar com o padrão novo reabre esses focos. Cada visita roda em 2 ondas; a sustentação roda a cada onda. Válida = auditor v23 + gabarito de até 20 palavras + totalmente sustentada. A deduplicação calibrada roda
só entre as válidas e o banco (`geracao_final_v3/banco.jsonl`, `BANCO.md`) guarda uma por grupo de equivalentes.
O que é só para retomada (respostas brutas, um arquivo por chamada) fica fora do Git (`.gitignore` na pasta).

    bash pipeline/qa_research/rodar_experimento_ab.sh final3            # retomável
    python -m pipeline.qa_research.experimento_ab final-v3 --etapas plano   # só mostra o tamanho

### Loops (`loops_v3.py`)

Gerações dirigidas na mesma pasta e na **mesma deduplicação** da principal (`retro_sem_memoria/dedup_validas`): toda
válida de um loop é comparada com todas as válidas já aceitas do documento, de qualquer origem, e uma visita só é
produtiva se trouxe válida nova. Mesmo mecanismo da principal (retroalimentação sem memória, externos, convertidas em
xadrez, auditor v23, 20 palavras, sustentação).

| Loop | O que muda | Visitas / paciência |
|---|---|---|
| `conceito`, `mecanismo`, `consequencia`, `diagnostico` (padrão); `procedimento`, `decisao` (se pedidos) | `prompts/final3_tipo.md` com definição, modo de fazer e defeitos do tipo (`loops_v3.json`); 0 a 3 questões só do tipo (as de outro tipo são descartadas); 4 boas e 4 ruins fixas do tipo (conceito: `exemplos_conceito.json`); sorteadas e convertidas só do tipo | 6 / 2; fecha na visita sem nenhuma questão |
| `composta` (padrão) | dois blocos distantes ([F1] e [F2], a 3 ou mais blocos um do outro; o par de cada bloco é o mais parecido pelos embeddings, gravado em `loop_composta/pares.json`); `prompts/final3_composta.md`; só ficam as que citam os dois blocos nos fundamentos | 3 / 1 |
| `reparo` (etapa `reparo3`) | conserta as reprovadas por um único defeito (só atalho, só várias respostas, ou gabarito não sustentado), de todas as origens: questão, parecer do revisor e questões já aceitas nos mesmos blocos; `prompts/final3_reparo.md`; a consertada volta ao auditor, à sustentação e à deduplicação; a seleção fica em `loop_reparo/selecao.jsonl` e só cresce | 1 tentativa |
| `manual` | 23 questões escritas à mão para 1.1 e 8.4 (`gestao_manuais.json`), sem gerador; mesmo auditor, sustentação e deduplicação | 1 |
| `gestao` | 1.1 e 8.4 com `prompts/final3_gestao.md` (o que tem conteúdo técnico nesses temas, atalhos típicos, teste de apagar do enunciado a falha, o objetivo e a categoria); boas fixas do outro documento (inclusive manuais) e ruins de atalho reais; sorteio com metade dos documentos de gestão vizinhos | 12 / 3 |

    bash pipeline/qa_research/rodar_experimento_ab.sh loops3                                # os do padrão
    bash pipeline/qa_research/rodar_experimento_ab.sh loops3 --loops procedimento,decisao    # outros

Quando o banco v3 já tem revisões, os exemplos sorteados dos loops usam o julgamento final: válidas reprovadas na
revisão de unicidade viram ruins com o motivo (cota própria), e metade das boas é das que o GPT-5 erra sem contexto.

Cada loop grava `loop_<nome>/banco.jsonl`, `banco_resumo.json` e `BANCO.md`; `LOOPS.md` resume o que cada um
acrescentou.

## Banco final v3 (`banco_v3.py`)

Roda depois de todas as gerações, sobre o banco já deduplicado (avaliação e revisão são pagas por questão; tudo é
incremental). Cada grupo de equivalentes vira um representante; regras locais (R2 gabarito no enunciado, R3 "por que
X não basta", R9 enunciado que remete ao texto); avaliação de GPT-4.1 Mini, GPT-4.1, GPT-5 mini, GPT-5 e GPT-5.4
(referência) com e sem contexto, resposta de até 20 palavras; revisão de **todas** as questões (`prompts/unicidade_v3.md`:
alternativa válida, gabarito vago, depende do documento, enunciado autocontido, trivial). Quando o representante cai,
o próximo equivalente do grupo entra na rodada seguinte (até 3 por grupo, `--rodadas 3`). Saída em
`relatorios/petroquest_banco_v3` (`banco.jsonl`, `poda.jsonl`, `revisoes.jsonl`, `resumo.json`, `BANCO.md`). Cada
questão do banco traz `evidencia`: os blocos e os trechos literais que sustentam o gabarito (da verificação de
sustentação), o gabarito de recuperação para avaliar RAG e memória, e `composicao` (simples ou composta).

## Verificação final (`verificacao_v3.py`, comando `verificacao-v3`, etapa `verif3`)

Roda no fim, depois da geração completa, sobre o banco v3: os representantes que a revisão manteve e os que ela cortou
por "outra resposta também correta" (R5) em grupos que ficaram sem representante. Por questão, das mais difíceis às
mais fáceis:

1. **alternativas** (`prompts/verif_alternativas.md`, GPT-5 high): um especialista vê SÓ a pergunta, sem gabarito nem
   documento, propõe de 1 a 3 respostas defensáveis e escreve consultas de busca em português e inglês;
2. **fontes**: busca nos corpora técnicos do refino (índices BM25 em `dataset/indices_refino`), independentes do
   documento de origem; até 6 trechos;
3. **decisão** (`prompts/verif_decisao.md`, GPT-5.4 high): o gabarito é correto, discutível ou incorreto (fonte externa
   confiável prevalece sobre o documento); cada resposta diferente é equivalente, válida e diferente, ou incorreta; e a
   decisão:
   - `manter`: um item, com os equivalentes como sinônimos;
   - `aceitar`: conjunto fechado de até 3 respostas certas (modo `qualquer`), cada uma com sinônimos;
   - `reescrever`: nova versão com a condição técnica que separa as respostas (ou com o elemento concreto no lugar de
     um gabarito abstrato). A reescrita passa pelo auditor v23 e pela sustentação; aprovada, substitui a original no
     grupo e volta à avaliação dos modelos, à revisão de unicidade e a esta verificação (sem nova reescrita);
   - `descartar`: gabarito incorreto ou discutível (R12), conjunto aberto, gabarito abstrato ou dependente do documento
     (R11).
   Perguntas que pedem mais de um elemento ("Quais...") usam o modo `todas`: 2 ou 3 itens, todos exigidos. A resposta
   padrão nunca entra no gabarito;
4. **rejulgamento** (`prompts/juiz_aceitas.md`): as respostas dos 5 modelos, com e sem contexto, são julgadas de novo
   contra o gabarito final, e a dificuldade do banco passa a usar esses vereditos.

A decisão é também o refinamento final da qualidade. O especialista avalia sete critérios (correção técnica,
unicidade, especificidade, autocontenção, suficiência, não trivialidade e clareza) como `ok`, `ajustado` ou `falha`,
pode reformular o gabarito para o nome técnico concreto do mesmo elemento e escreve uma explicação limpa, sem rótulos
de bloco nem menção ao documento. Com `manter` ou `aceitar` nenhum critério fica em falha. A postura é exigente com
erro técnico e generosa com a forma: a ordem de preferência é manter (com ajustes) > aceitar > reescrever >
descartar, e o prompt lista o que não é motivo de descarte (dificuldade, alternativa genérica, premissa ausente). Os
registros guardam a versão dos prompts: mudar um prompt refaz as decisões na execução seguinte.

Calibração do rigor antes da rodada completa: `bash pipeline/qa_research/rodar_experimento_ab.sh verif3amostra`
(`verificacao-v3 --calibracao 200`) refina 200 questões sorteadas (sempre as mesmas) e grava `VERIFICACAO.md`
(decisões, critérios, exemplos de cada decisão) e `verificacao.jsonl`.

Cada questão do banco ganha `gabarito` (`{"modo", "itens": [{"resposta", "sinonimos"}]}`), `verificacao` (decisão,
gabarito, apoio externo, motivo e fontes usadas) e, se for o caso, `reescrita_de`. `verificacao.jsonl` guarda os
registros sem o texto das fontes; as pastas `verificacao/`, `reescritas/` e `rejulgamento/` ficam fora do git. Três
chamadas por questão; retomável e incremental (`--rodadas 4`).

## Calibração do atalho (`atalho_v3.py`)

300 reprovadas só por atalho e 300 válidas da principal, respondidas sem contexto por GPT-4.1 Mini e GPT-5 mini (20
palavras, juiz padrão): mede se o atalho do auditor corresponde a questões de fato mais fáceis
(`relatorios/calibracao_atalho_v3/ATALHO.md`).

## Ordem recomendada

    bash pipeline/qa_research/rodar_experimento_ab.sh atalho3       # minutos; informa a leitura do conserto
    bash pipeline/qa_research/rodar_experimento_ab.sh completo3     # final3 -> reparo3 -> banco3 -> loops3 -> reparo3 -> banco3
    bash pipeline/qa_research/rodar_experimento_ab.sh verif3        # verificação final do banco v3

    bash pipeline/qa_research/rodar_experimento_ab.sh banco3

## Robustez

Toda unidade (bloco, encadeamento, foco, lote de auditoria, questão na deduplicação ou na sustentação, par da
calibração) é salva em arquivo próprio. Uma falha fica registrada em `falhas/` e não afeta as demais; o script tenta
de novo até 3 vezes por etapa, e repetir o comando retoma sem refazer nada.

## Comandos

```bash
bash pipeline/qa_research/rodar_experimento_ab.sh plano          # sem API
bash pipeline/qa_research/rodar_experimento_ab.sh                # etapas 0 a 3
bash pipeline/qa_research/rodar_experimento_ab.sh sustentacao B  # etapa 4 no braço escolhido
bash pipeline/qa_research/rodar_experimento_ab.sh saturacao D    # saturação por foco no braço escolhido
```

Testes offline: `python -m pytest pipeline/qa_research/experimento_ab/tests -q`.
