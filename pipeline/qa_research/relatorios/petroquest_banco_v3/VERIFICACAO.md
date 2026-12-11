# Refinamento final do banco v3

Questões verificadas: 8789; sem decisão (filtro do provedor ou resposta inválida): 7.

## Decisões

| Decisão | Questões | % |
|---|---|---|
| manter | 7081 | 80.6% |
| reescrever | 901 | 10.3% |
| aceitar | 799 | 9.1% |
| descartar | 8 | 0.1% |

Gabarito: {'correto': 8284, 'discutivel': 498, 'incorreto': 7}. Fontes externas: {'sem_evidencia': 4710, 'confirma': 4049, 'contradiz': 30}.

Reescritas: 439 aprovadas pelo auditor e pela sustentação, 462 reprovadas.

## Critérios de qualidade

| Critério | ok | ajustado | falha |
|---|---|---|---|
| correcao_tecnica | 6629 | 2109 | 51 |
| unicidade | 6434 | 1460 | 895 |
| especificidade | 4056 | 4629 | 104 |
| autocontencao | 8663 | 22 | 104 |
| suficiencia | 7831 | 221 | 737 |
| nao_trivialidade | 8787 | 0 | 2 |
| clareza | 7239 | 753 | 797 |

Gabaritos reformulados (manter ou aceitar com outra redação): 7335.

## Exemplos

### manter

- **A vazão segue acima da meta, mas reaparecem pequenos vazamentos em selo e flange, e algumas ocorrências exigem isolamento local. Para que o gatilho decisório não trate isso como desempenho sustentável só pelo resultado, que condição deve ser combinada com a vazão?**
  - gabarito: Condição de barreira → Saúde das barreiras (ou Condição de barreira, Saúde das barreiras de processo, Integridade de contenção, Barreira degradada)
  - correto; critérios ajustados ou em falha: especificidade; O cenário descreve perda de contenção recorrente, que tecnicamente aponta para degradação de barreira e não para um problema de conformidade. Ajustei o gabarito para um termo mais específico e aceitei como equivalentes formulações de integridade ligadas à contenção.
- **Na entrega de óleo ao navio aliviador, o skid reconhecido fica indisponível e se propõe usar apenas um MPFM com boa repetibilidade local para seguir a descarga e registrar o volume até o retorno do sistema oficial. Como esse dado deve ser classificado nesse período?**
  - gabarito: Medição operacional → Medição operacional (ou dado operacional, dado para controle operacional, medição operacional indicativa)
  - correto; critérios ajustados ou em falha: nenhum; A pergunta já exclui equivalência metrológica: boa repetibilidade local de um MPFM não transforma o dado em medição oficial. As demais respostas aceitáveis apenas renomeiam a mesma classe operacional.
- **Entre duas campanhas, parte do condensado foi enviada aos tanques de óleo. No fechamento do lote comercial seguinte, a equipe vai reconciliar a entrega com quantidades a bordo, sem usar a produção em linha como substituta. Que conceito específico de estoque deve servir de referência?**
  - gabarito: Estoque transferível → Estoque transferível de óleo (ou estoque transferível, estoque transferível nos tanques de carga)
  - correto; critérios ajustados ou em falha: especificidade; O enunciado separa entrega comercial de produção em linha e introduz condensado desviado aos tanques de óleo; isso exige o recorte do estoque que compõe a entrega, não o inventário genérico dos tanques.
- **Para fechar o mês, querem usar a vazão de uma linha de gás antes do anti-surge, ainda sujeita a arraste de líquido e a troca de destino entre exportação e fuel gas. Na arquitetura de medição, que natureza específica esse valor mantém?**
  - gabarito: Dado de processo. → Dado de processo operacional (ou medição operacional, medição de processo, indicador de processo, valor de processo)
  - correto; critérios ajustados ou em falha: especificidade; O enunciado exclui medição oficial ao indicar ponto antes do anti-surge, com arraste de líquido e destinação variável; sobra a classe de dado de processo operacional. As demais respostas defensáveis são apenas reformulações dessa mesma classificação.
- **Durante offloading por janela, o skid oficial mantém verificações metrológicas válidas. Porém, a linha de vazão mínima da bomba e um retorno operacional devolvem óleo do circuito de exportação para tanque, e a reconciliação com inventários, linha e mangote diverge do recebido pelo navio. Que condição técnica específica do ponto de medição explica melhor esse quadro?**
  - gabarito: Fronteira efetiva de custódia alterada. → Ponto de medição a montante dos retornos ao tanque (ou Fronteira de custódia mal definida, Fronteira metrológica alterada, Medição antes das derivações de retorno, Medidor antes dos retornos)
  - correto; critérios ajustados ou em falha: especificidade; O cenário descreve um ponto oficial que mede a montante de recirculações/retornos ao tanque, alterando a fronteira efetiva de custódia. As alternativas restantes ou só repetem a causa operacional sem nomear essa condição, ou dependem de hipótese adicional de totalização.
- **Para recuperar slop no offloading, uma linha antes descomissionada que atravessa tanques de carga foi realinhada temporariamente ao circuito de exportação; inspeção, verificação independente de alinhamento e gestão de mudança já foram executadas, e o skid permaneceu no lugar. Que providência formal adicional de medição oficial ainda pode ser necessária?**
  - gabarito: atualização da documentação submetida à ANP → Atualização documental do ponto oficial de medição (ou atualização documental da fronteira de custódia, atualização documental da fronteira metrológica, atualização da documentação do ponto de medição, atualização da documentação metrológica junto à ANP)
  - correto; critérios ajustados ou em falha: correcao_tecnica, especificidade; O cenário descrito pode mudar a fronteira metrológica sem mudar o skid; a providência adicional pertinente é atualizar formalmente a documentação do ponto oficial perante a ANP. As demais respostas tratam de calibração/certificação do hardware ou de controles operacionais já executados.

### aceitar

- **Na entrega ao aliviador, um MPFM em linha mostra boa repetibilidade local, e a equipe quer tratá-lo como dado oficial apenas porque está no ponto em que a posse muda entre as partes. Que aceitação específica ainda é necessária para esse uso?**
  - gabarito: Aceitação regulatória específica. → Qualquer um de: Aceitação regulatória específica para transferência de custódia (ou aprovação regulatória específica, aceitação da ANP, aprovação da ANP); Enquadramento metrológico formal para transferência de custódia (ou aceitação metrológica formal, aprovação metrológica legal, certificação metrológica oficial)
  - correto; critérios ajustados ou em falha: unicidade, clareza; O núcleo técnico correto é a necessidade de aprovação formal para uso oficial do MPFM. Como o enunciado fala genericamente em “aceitação específica”, especialistas podem responder em chave regulatória ou metrológica; por isso, a melhor decisão é aceitar ambas.
- **Com o óleo medido antes dos tanques e, depois, transferido ao aliviador por skid no offloading, cogita-se usar o dado desse skid para apuração regulatória sem mudar hardware. Para definir a classe válida desse dado, que referência técnica deve prevalecer?**
  - gabarito: Fronteira aprovada da medição. → Qualquer um de: Fronteira de medição aprovada da unidade (ou fronteira oficial de medição, ponto oficial reconhecido, fronteira econômica aprovada, arranjo aprovado da unidade); Aprovação regulatória do ponto de medição (ou plano de medição aprovado, aprovação do sistema de medição, classificação aprovada do ponto)
  - correto; critérios ajustados ou em falha: correcao_tecnica, unicidade, especificidade, clareza; A classe regulatória depende da fronteira oficial/aprovação específica da instalação, não da localização do skid. Como a redação fala em “referência técnica”, também é defensável responder pela aprovação regulatória que formaliza essa fronteira.
- **Após mudanças bruscas de contrapressão na linha em que o DPR atua, o TOG da água tratada sobe; ao mesmo tempo, a corrente oleosa do estágio perde recuperação e passa a arrastar mais água. Qual desajuste técnico específico deve ser suspeitado primeiro?**
  - gabarito: Erro de split do hidrociclone → Qualquer um de: Split do hidrociclone desajustado (ou erro de split do hidrociclone, split fora da faixa, split errado do hidrociclone); Controle do DPR no overflow desajustado (ou desregulagem do DPR, setpoint incorreto do DPR, contrapressão do overflow desajustada)
  - correto; critérios ajustados ou em falha: unicidade, clareza; O gabarito original está tecnicamente certo, mas o enunciado também permite como resposta válida nomear o desajuste do próprio DPR/contrapressão no overflow, que é a malha indicada como origem do desvio. A correção adequada é aceitar ambos, em vez de descartar.
- **Óleo sobe na saída aquosa e a corrente oleosa do hidrociclone perde recuperação com arraste de água; tendência e campo confirmam interface do separador estável. Em qual corrente manipulada deve ser procurado primeiro o desajuste responsável?**
  - gabarito: Overflow do hidrociclone → Qualquer um de: Overflow/rejeito oleoso do hidrociclone (ou corrente oleosa, corrente de reject, linha de reject, saída oleosa); Underflow aquoso do hidrociclone (ou corrente aquosa, descarga aquosa, saída aquosa, linha de underflow)
  - correto; critérios ajustados ou em falha: correcao_tecnica, unicidade, especificidade, suficiencia, clareza; A resposta pretendida é tecnicamente boa, mas o enunciado não fixa a filosofia de controle do hidrociclone. Por isso, além do overflow/reject, também deve ser aceita a linha aquosa/underflow quando ela é a corrente manipulada que define a contrapressão e o split.
- **Pretende-se misturar água do mar tratada com água produzida tratada antes do bombeamento de injeção. A mistura só pode seguir se não aumentar a incrustação nem afetar o consumidor mais sensível a jusante. Qual elemento do sistema deve balizar esse critério de compatibilidade?**
  - gabarito: Poço injetor → Qualquer um de: Poço injetor (ou poço de injeção); Zona de injeção do reservatório (ou formação injetora, formação do reservatório, zona injetora)
  - correto; critérios ajustados ou em falha: unicidade, autocontencao, clareza; “Poço injetor” é tecnicamente correto, mas a redação também permite a leitura de que o limitante é a formação/zona de injeção do reservatório. Como esse conjunto alternativo é pequeno e fechado, a melhor correção é aceitar ambos.
- **Na SRU, a vazão normalizada de permeado cai e a pressão diferencial sobe, mas as amostras da água em escoamento mostram baixa contagem de microrganismos dispersos. Que investigação específica deve ser acrescentada ao monitoramento para verificar o mecanismo mais provável?**
  - gabarito: Análise de depósitos ou biofilmes. → Qualquer um de: Análise direta de depósitos ou biofilme aderido (ou análise de biofilme aderido, swab de superfície, autópsia de membrana); Medição de ATP sésil em superfícies ou depósitos (ou ATP em biofilme, biofilm ATP, ATP de biomassa aderida); Monitor de biofilme (BFR) (ou biofilm monitor, BFR monitor, biofilm formation rate)
  - correto; critérios ajustados ou em falha: correcao_tecnica, unicidade, especificidade, clareza; O gabarito original está tecnicamente certo, mas a pergunta também comporta ATP sésil em superfícies/depostos e monitor de biofilme/BFR como respostas defensáveis. O conjunto de respostas corretas permanece pequeno e fechado, então é melhor aceitar essas alternativas do que reescrever.

### reescrever

- **loop_composta:01_01:001x005:v1:1**
  - gabarito: ?
  - reescrita (aprovada): Durante atraso de exportação, a disponibilidade do processo segue alta e o KPI de perdas cai. Os níveis congelados dos tanques já foram identificados e tratados como inválidos na base. Antes de atribuir o resultado à operação ou à logística, que checagem de consistência ainda falta fazer? → Reconciliação entre inventário da tancagem e balanço de massa.
  - correto; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito é tecnicamente correto, mas a redação atual abre respostas também defensáveis sobre flags/last value e qualidade metrológica da medição. A reescrita acrescenta que esse tratamento de dados já foi feito, deixando como checagem decisiva apenas a reconciliação inventário–balanço de massa.
- **loop_composta:02_02:018x022:v1:1**
  - gabarito: ?
  - reescrita (aprovada): Sem mudança de blend, temperatura do processo, salinidade, fornecedor ou setpoint, o desemulsificante escureceu após semanas em tanque sob insolação direta; a amostra não mostrou água livre nem mistura com outros químicos. Em operação, a separação ficou lenta, a interface engrossou e a água no óleo subiu, com dosagem estável. Que condição explica melhor? → Degradação do desemulsificante por armazenamento inadequado.
  - discutivel; critérios ajustados ou em falha: unicidade, suficiencia; O enunciado original aponta produto fora de condição, mas não distingue de forma única degradação por armazenamento de contaminação ou incompatibilidade no tanque. Reescrevi incluindo dados que excluem essas alternativas e isolam a perda de desempenho por estocagem inadequada.
- **loop_composta:02_03:010x023:v1:1**
  - gabarito: ?
  - reescrita (aprovada): Com TOG confirmado por medição confiável e amostra rastreável, sem seguir no overboard e sem depender de armazenamento temporário, qual linha o arranjo deve prever para receber a água fora de especificação? → Linha própria segregada de recirculação/retorno ao processamento.
  - discutivel; critérios ajustados ou em falha: unicidade, especificidade, suficiencia, clareza; O enunciado atual não fecha o conjunto de respostas: além de uma linha segregada de retorno ao processamento, uma linha dedicada para tanque segregado também é defensável. A reescrita exclui o armazenamento temporário e transforma o gabarito em um elemento concreto.
- **Um manifold submarino foi incluído por engano no escopo do sistema de água do mar para injeção. A corrente que o atravessa já foi entregue em especificação ao sistema de injeção. Qual trecho funcional foi confundido?**
  - gabarito: Trecho de alta pressão da injeção.
  - reescrita (reprovada): Na divisão funcional entre preparo da água do mar e o trecho único que leva a água tratada, já em especificação, sob pressão até os poços, um manifold submarino foi colocado por engano no primeiro escopo. Qual é o nome desse trecho? → Trecho de alta pressão da injeção.
  - correto; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito é tecnicamente defensável, mas o enunciado não fixa a granularidade do “trecho funcional” e também admite respostas como malha/rede submarina de injeção. A reescrita fecha essa ambiguidade ao pedir explicitamente o nome do trecho funcional mais amplo.
- **loop_composta:02_04:022x035:v1:1**
  - gabarito: ?
  - reescrita (aprovada): Após intervenção na interface entre desaeração e gás de serviço, a bomba de injeção passa a vibrar, perder capacidade e oscilar corrente; nível do vaso normal, sem indício de entupimento a montante. Qual perda de barreira nessa interface deve ser suspeitada primeiro? → Perda de segregação entre gás de serviço e água desaerada.
  - discutivel; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O enunciado atual não fecha em “retrocontaminação por ar”: também são defensáveis ingresso de gás pela interface, perda de selo/isolamento e válvula passando. Como a resposta padrão fica aceitável sob a redação atual, a correção exige reescrever a pergunta para pedir explicitamente a falha de barreira da interface.
- **loop_composta:02_07:002x032:v2:1**
  - gabarito: ?
  - reescrita (aprovada): Na medição de exportação, a corrente segue com gás livre, água dispersa e golfadas após esgotar redução de carga e recirculações. Confirmou-se que a instabilidade decorre da combinação de poços em produção e do arranjo das linhas/unidades em serviço. Que revisão operacional sistêmica deve ser feita? → Revisar o alinhamento operacional dos poços e da planta.
  - discutivel; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito é tecnicamente defensável, mas a pergunta atual não fecha o conjunto de respostas corretas: estabilização a montante, contrapressão e revisão de transferência também cabem. A reescrita acrescenta a condição causal que torna o alinhamento operacional a resposta específica.

### descartar

- **Após mudança no lineup de poços, o primeiro sintoma aparece a jusante: drenagens frequentes e subida de nível no scrubber de sucção, embora o separador não mostre desvio claro. Mesmo com slug catcher a montante, que limitação operacional do separador isso sugere?**
  - gabarito: Capacidade hidráulica insuficiente para absorver transientes
  - discutivel; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito é tecnicamente plausível, mas o enunciado não traz dados para distinguir capacidade dinâmica global de outros gargalos igualmente compatíveis com o sintoma, como limite de gás/demister, retenção líquida ou faixa do inlet. Como a reescrita não é permitida, a falta de unicidade torna a questão imprópria para publicação.
- **Após mudança de vento, onda e corrente, o FPSO passa a aproar-se às cargas ambientais. Que arranjo de amarração esse comportamento indica?**
  - gabarito: Turret
  - discutivel; critérios ajustados ou em falha: unicidade, suficiencia; O comportamento descrito indica capacidade de weathervaning, que não é exclusiva de turret: também é compatível com amarração em ponto único e suas variantes. Como o enunciado não traz dado que feche a resposta em turret e a reescrita não é permitida, a questão deve ser descartada.
- **No FPSO, quando a contrapressão de exportação se altera, como isso aparece imediatamente no trem de compressão?**
  - gabarito: Nova carga sobre o trem
  - discutivel; critérios ajustados ou em falha: unicidade, especificidade, suficiencia, clareza; O gabarito é tecnicamente plausível, mas a pergunta não fixa uma manifestação única: contrapressão de exportação pode ser respondida corretamente como nova carga, variação de pressão de descarga, deslocamento do ponto de operação ou atuação de reciclo/anti-surge. Como a reescrita não é permitida, a ambiguidade não tem conserto operacional.
- **Em um retrofit parcial de automação, comandos e medições continuam trafegando entre módulos novos e legados, mas as interfaces não foram validadas. Sem interromper o controle básico, qual capacidade da camada de supervisão pode ser perdida especificamente?**
  - gabarito: Perda de diagnósticos.
  - discutivel; critérios ajustados ou em falha: unicidade, suficiencia, clareza; “Perda de diagnósticos” é tecnicamente plausível, mas o enunciado também admite, sem dados que as excluam, perda de SOE/timestamp, de alarmes/eventos e de indicação de qualidade/status dos dados. Como a reescrita não é permitida, o conjunto de respostas corretas fica aberto demais para publicação.
- **Durante SIMOPS, a suspensão foi emitida pela autoridade competente, repetida corretamente por todas as frentes, e não havia falha de rádio nem necessidade de novo isolamento físico; ainda assim, cada setor seguiu sua própria PT e só a manutenção parou. Que mecanismo integrado de coordenação das PTs faltou?**
  - gabarito: Leitura comum do quadro diário de PTs e restrições.
  - discutivel; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito é tecnicamente plausível, mas o enunciado pede genericamente um mecanismo integrado de coordenação das PTs e não fornece dado que exclua outras respostas igualmente defensáveis. Como a reescrita não é permitida, o conjunto de respostas corretas permanece aberto.
- **Após o trip de uma bomba de drenagem, o sistema receptor está disponível, o alinhamento já foi fisicamente confirmado e o nível do recipiente está normal. Persistem ruído de sucção e borbulhamento anormal. Antes do religamento, qual verificação obrigatória ainda falta?**
  - gabarito: Verificação da causa hidráulica do trip.
  - discutivel; critérios ajustados ou em falha: unicidade, especificidade, suficiencia, clareza; O gabarito é tecnicamente plausível, mas abstrato demais para a forma como a pergunta foi escrita. Com os dados do enunciado, várias verificações hidráulicas concretas permanecem igualmente defensáveis, deixando o conjunto de respostas corretas aberto e sem conserto permitido por reescrita.

