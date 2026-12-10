# Refinamento final do banco v3

Questões verificadas: 200; sem decisão (filtro do provedor ou resposta inválida): 0.

## Decisões

| Decisão | Questões | % |
|---|---|---|
| manter | 183 | 91.5% |
| reescrever | 10 | 5.0% |
| aceitar | 7 | 3.5% |

Gabarito: {'correto': 193, 'discutivel': 7}. Fontes externas: {'sem_evidencia': 107, 'confirma': 93}.

Reescritas: 1 aprovadas pelo auditor e pela sustentação, 9 reprovadas.

## Critérios de qualidade

| Critério | ok | ajustado | falha |
|---|---|---|---|
| correcao_tecnica | 148 | 52 | 0 |
| unicidade | 169 | 21 | 10 |
| especificidade | 83 | 114 | 3 |
| autocontencao | 199 | 0 | 1 |
| suficiencia | 188 | 2 | 10 |
| nao_trivialidade | 200 | 0 | 0 |
| clareza | 182 | 9 | 9 |

Gabaritos reformulados (manter ou aceitar com outra redação): 183.

## Exemplos

### manter

- **Após intervenção de automação, a totalização oficial passou a divergir, sem mudança compatível em vazão indicada, pressão, temperatura ou qualidade do fluido. Para localizar uma alteração silenciosa no cálculo oficial, que registro específico do próprio sistema deve ser consultado primeiro?**
  - gabarito: Trilha de auditoria do computador de vazão. → Trilha de auditoria do computador de vazão (ou Audit trail do flow computer, Registro de mudanças de configuração do computador de vazão, Registro de auditoria do computador de vazão, Log de eventos de configuração do computador de vazão)
  - correto; critérios ajustados ou em falha: nenhum; A pergunta é autônoma e aponta de forma suficientemente fechada para o registro que evidencia alterações silenciosas no processamento metrológico: a trilha de auditoria do computador de vazão. As respostas centradas em software ou logs genéricos de automação são mais amplas que o elemento pedido e não identificam o registro metrológico específico.
- **Ao elevar a captação num trem sem SRU e sem anormalidade no controle principal de sólidos, a pressão no header de injeção ainda permanece estável, mas o nível do vaso de sucção cai. No mesmo período, o oxigênio dissolvido também sobe em um sistema com contator de membranas. Qual etapa específica deve ser tratada como gargalo inicial?**
  - gabarito: Desaeração por membranas. → Desaeração no contator de membranas (ou desaeração por membranas, contator de membranas, desoxigenação no contator de membranas, desgasificador de membrana)
  - correto; critérios ajustados ou em falha: especificidade; A elevação do oxigênio dissolvido localiza a perda de desempenho na etapa de desaeração por membranas, enquanto a queda do nível com header estável apenas denuncia o amortecimento hidráulico do vaso de sucção. Não surgiu alternativa tecnicamente correta e distinta do gabarito.
- **Sem aumento correspondente da saída de gás, a pressão do primeiro estágio sobe; logo depois, o vaso de sucção do compressor entra em alto nível e a máquina perde estabilidade. Na linha de gás entre separação e compressão, que condição específica melhor conecta esses sinais?**
  - gabarito: Acúmulo de líquido na linha de gás. → Acúmulo de líquido na linha de gás (ou Acúmulo de condensado na linha de gás, Líquido acumulado na linha de gás, Hold-up de líquido na linha de gás)
  - correto; critérios ajustados ou em falha: nenhum; O gabarito é o único que explica simultaneamente a subida de pressão no primeiro estágio e o alto nível/instabilidade na sucção do compressor. As demais respostas são genéricas demais ou dependem de premissas extras não dadas, como hidratos, trecho frio ou um equipamento específico.
- **Após integrar módulos, a ESD pode abrir várias BDVs enquanto outros volumes são isolados, e a contrapressão do header varia durante o evento. Na verificação do sistema receptor, que grandeza única deve ser usada, em vez de somar as capacidades nominais de uma PSV e de uma BDV do mesmo sistema?**
  - gabarito: Vazão efetiva do pior cenário ao flare → Vazão efetiva do cenário governante no sistema receptor (ou vazão efetiva que chega ao flare, carga efetiva de alívio/blowdown do cenário, vazão do pior caso ao flare)
  - correto; critérios ajustados ou em falha: especificidade; A pergunta converge para um único parâmetro técnico: a vazão efetiva do cenário governante que realmente chega ao sistema receptor. As demais respostas aceitáveis são apenas reformulações dessa mesma grandeza; pressão no header e capacidades nominais/combinadas não respondem ao que foi pedido.
- **Após declínio sustentado de produção, sem golfadas relevantes, o controle do separador fica instável e o compressor passa a caçar na sucção com maior atuação de reciclo/anti-surge. Que regime operacional do vaso explica melhor esse conjunto?**
  - gabarito: Subcarga abaixo do turndown efetivo → Subcarga abaixo do turndown efetivo do separador (ou Operação abaixo do turndown do separador, Abaixo da vazão mínima estável do separador, Subcarga abaixo do mínimo operacional, Subcarga abaixo do turndown projetado)
  - correto; critérios ajustados ou em falha: nenhum; O enunciado delimita bem um quadro de baixa carga sustentada no separador e pede explicitamente o regime do vaso; as alternativas restantes ou nomeiam o mesmo fenômeno com outras palavras, ou introduzem causas sem indícios suficientes.
- **Após trocar o produto de inibição de hidrato a montante, a desidratação por TEG passou a espumar, perder mais reposição, oscilar nível e piorar o ponto de orvalho da água do gás. Scrubbers/coalescedores mantiveram drenagem e ΔP usuais, e não houve mudança em bombas, trocadores ou refervedor. Qual causa específica melhor liga a mudança aos sintomas?**
  - gabarito: Contaminação do TEG por químico incompatível. → Contaminação do TEG por inibidor de hidrato incompatível (ou Arraste do novo inibidor para o TEG, Novo inibidor incompatível contaminando o TEG, Tensoativo do novo inibidor no TEG)
  - correto; critérios ajustados ou em falha: correcao_tecnica, unicidade, especificidade; O enunciado fecha a causa em contaminação do TEG ligada ao produto recém-trocado, com exclusão prática de falha mecânica e de separação. Ajustei o gabarito para nomear explicitamente o novo inibidor de hidrato incompatível como agente causal.

### aceitar

- **Antes de aceitar detector isolado, setpoint alterado ou votação desativada, que referência técnica diz se a barreira ainda atende ao cenário no modo, no tempo e nas condições requeridas?**
  - gabarito: Padrão de desempenho → Qualquer um de: Padrão de desempenho da barreira (ou Performance standard, Padrão de desempenho do ECSO); SRS da barreira instrumentada (ou Especificação de Requisitos de Segurança, Especificação funcional de segurança)
  - correto; critérios ajustados ou em falha: unicidade, especificidade; O gabarito original está tecnicamente correto e é a referência mais geral na gestão de barreiras. Porém, como o enunciado usa exemplos típicos de barreiras instrumentadas e não restringe a referência ao framework de performance standards, a SRS também é defensável e deve ser aceita.
- **No gerador por membranas, o pré-tratamento deixou passar água e óleo para o ar de alimentação. Além do desvio imediato do produto, que efeito tende a ser antecipado no elemento separador?**
  - gabarito: Degradação das membranas. → Qualquer um de: Dano prematuro à membrana (ou degradação da membrana, contaminação da membrana, fouling da membrana, molhamento da membrana, envenenamento da membrana, colmatagem do elemento); Perda prematura de seletividade/desempenho (ou perda de permeabilidade, redução de eficiência do módulo, queda antecipada de desempenho); Vida útil reduzida do módulo (ou envelhecimento acelerado, substituição antecipada do módulo)
  - correto; critérios ajustados ou em falha: unicidade, especificidade, clareza; O gabarito original está tecnicamente correto, mas a redação admite também como respostas suficientes a perda prematura de desempenho seletivo e a redução de vida útil do módulo. Como o conjunto correto é pequeno e fechado, a melhor decisão é aceitar essas variantes.
- **Num teste com alarme de gás mantido ativo, a insuflação para e o damper fecha; ocorre uma falta breve de energia e, no retorno, o ventilador volta em automático e o damper reabre sem reset. Qual a causa primária desse retorno inseguro?**
  - gabarito: Ausência de retenção do trip no retorno de energia. → Qualquer um de: Trip de gás sem retenção no retorno de energia (ou intertravamento não retentivo, ausência de latch do trip, sem memória do alarme, sem trava do shutdown); Auto-restart sem bloqueio por alarme de gás ativo (ou partida automática sem inibição do trip, restart ignora gás ativo, rearme automático indevido, permissiva de partida sem bloqueio)
  - correto; critérios ajustados ou em falha: unicidade, clareza; O gabarito é tecnicamente correto, mas o enunciado também permite a resposta de que a permissiva de auto-restart ignorou o alarme de gás ainda ativo. Como esse conjunto alternativo é pequeno e fechado, a melhor solução é aceitar ambas.
- **Produtos de corrosão passaram pela filtração; o ΔP do adsorvedor sobe campanha após campanha, o perfil de temperatura segue regular e a secagem perde fôlego. Que mecanismo no adsorvente liga os sólidos a esse comportamento?**
  - gabarito: Bloqueio de poros. → Qualquer um de: Bloqueio de poros (ou cegamento de poros, entupimento das bocas de poro, obstrução de macroporos); Colmatação intersticial do leito (ou obstrução dos interstícios por finos, plugging do leito por finos)
  - correto; critérios ajustados ou em falha: correcao_tecnica, unicidade, suficiencia, clareza; O bloqueio de poros é tecnicamente correto, mas o enunciado não exclui com robustez a colmatação intersticial do leito por finos, que também explica ΔP crescente com perda de secagem e perfil térmico regular. A correção adequada é aceitar ambos e manter canalização como errada.
- **Num painel do costado sujeito à compressão, uma perda de metal ampla e relativamente uniforme gerou restrição maior que um ponto mais fino, porém isolado. Que mecanismo estrutural faz o dano distribuído pesar mais nesse caso?**
  - gabarito: Flambagem do painel. → Qualquer um de: Flambagem do painel (ou buckling do painel, flambagem por compressão do painel, flambagem global do painel, flambagem do conjunto placa-enrijecedor); Redução da largura efetiva do painel (ou aumento da esbeltez do painel, perda de largura efetiva, largura efetiva reduzida sob compressão)
  - correto; critérios ajustados ou em falha: nenhum; O núcleo técnico é a instabilidade de um painel comprimido com perda distribuída de espessura. Além de “flambagem do painel”, é defensável aceitar a formulação por “redução da largura efetiva/aumento da esbeltez”, que responde adequadamente ao mecanismo pedido.
- **As leituras estavam aceitáveis para entrada; ao avançar a limpeza interna, o tóxico volta a subir sem nova alimentação, falha de isolamento ou mudança de ventilação. Que mecanismo específico liga a limpeza a essa reversão?**
  - gabarito: Reliberação de vapores por resíduos aderidos. → Qualquer um de: Reliberação de vapores de borras e incrustações (ou dessorção de tóxico adsorvido, liberação de vapores de resíduos aderidos); Mobilização de bolsões ou inventário residual retido (ou liberação de bolsões residuais, contaminantes retidos em pontos cegos, inventário residual em pontos baixos)
  - correto; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito principal está tecnicamente correto, mas o enunciado também admite a liberação de inventário residual retido em bolsões ou pontos cegos durante a limpeza. Como o conjunto de respostas defensáveis fica fechado em dois mecanismos concretos, a melhor decisão é aceitar ambos.

### reescrever

- **Para recuperar o tratamento da água produzida, a dosagem do aditivo foi elevada bem acima do habitual; o TOG do descarte não mudou. Que parâmetro ambiental específico ainda pode subir nesse efluente?**
  - gabarito: Toxicidade residual.
  - reescrita (reprovada): Para recuperar o tratamento da água produzida, a dosagem do aditivo foi elevada muito acima do habitual; o TOG do descarte não mudou. Mesmo assim, qual parâmetro ecotoxicológico do efluente pode piorar pela sobra de químico dissolvido? → Toxicidade residual.
  - discutivel; critérios ajustados ou em falha: unicidade, suficiencia, clareza; “Toxicidade residual” é tecnicamente correta, mas o enunciado original é amplo demais e admite outros parâmetros ambientais que também podem subir com sobredosagem, como DQO e TOC. A reescrita fecha o alvo para o parâmetro ecotoxicológico pretendido.
- **Falha de ar levou válvulas automáticas às posições de falha durante o shutdown. Sem conferir a posição real delas antes da repartida, que desvio específico tende a aparecer entre vasos?**
  - gabarito: Desbalanceamento de inventário entre vasos.
  - reescrita (reprovada): Após perda de ar de instrumentos no shutdown, válvulas automáticas foram para fail position. Na repartida, as pressões já se estabilizaram, mas os níveis dos vasos passam a divergir do previsto. Sem outra causa dominante, que desvio entre vasos deve ser suspeitado? → Desbalanço de inventário entre vasos.
  - correto; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito é tecnicamente válido, mas o enunciado original não exclui outros desvios igualmente possíveis após fail position, como desvio de pressão, equalização indevida ou fluxo reverso. A reescrita fecha a resposta ao informar pressão estabilizada e divergência de níveis.
- **Sem mudança relevante de química, a vazão subiu e a linha passou a arrastar areia. No cotovelo logo após uma redução, que padrão específico tende a aparecer no mapa de espessura?**
  - gabarito: Perda de espessura assimétrica e acelerada.
  - reescrita (reprovada): Sem mudança relevante de química, a vazão subiu e a linha passou a arrastar areia. Em um cotovelo imediatamente a jusante de uma redução, em que região o mapa de espessura tende a concentrar o afinamento típico? → No extradorso do cotovelo.
  - discutivel; critérios ajustados ou em falha: unicidade, especificidade, suficiencia, clareza; O fenômeno-base está correto, mas o enunciado pede um desenho específico do mapa e admite mais de uma morfologia plausível. A reescrita cobra o aspecto robusto e unívoco: a concentração do afinamento no extradorso.
- **Dois tratadores recebem a mesma alimentação, com mesma temperatura e química. Nas oscilações de teor de água, o vaso mais compacto perde especificação; o maior permanece estável, e ambos voltam ao normal quando a carga estabiliza. Qual a causa primária no vaso compacto?**
  - gabarito: Arranjo convencional de alta velocidade.
  - reescrita (reprovada): Em dois tratadores eletrostáticos convencionais com mesma carga, temperatura, química e mesmo tempo de residência útil em regime, o mais compacto perde especificação quando oscila o teor de água; o maior, com alimentação abaixo da região energizada, permanece estável. Qual arranjo do vaso compacto explica essa maior sensibilidade? → Arranjo convencional de alta velocidade.
  - correto; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito é tecnicamente correto, mas o enunciado original não isola essa causa de outras também defensáveis, como menor amortecimento hidráulico, instabilidade de interface ou má distribuição na entrada. A reescrita fixa o tempo de residência e explicita a diferença geométrica relevante.
- **A sequência de descarga segue o plano e não há outras transferências internas, mas, com vento, corrente, distância e aproamento relativo estáveis, a banda cresce e a geometria entre manifold, mangueira e hawser sai da condição segura. Qual a causa primária?**
  - gabarito: Lastro não acompanhando a sequência de tancagem.
  - reescrita (reprovada): Durante o offloading, a retirada de óleo dos tanques planejados ocorre conforme o plano, sem assimetria entre bombordo e boreste, e não há outras transferências internas. Mesmo com vento, corrente, distância e aproamento relativo estáveis, a banda do FPSO cresce e a geometria manifold-mangueira-hawser sai da faixa segura. Qual a causa primária? → Lastro não acompanhando a sequência de tancagem.
  - discutivel; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito é tecnicamente plausível, mas o enunciado original não exclui retirada desigual de carga entre bombordo e boreste e nem explicita que a banda é do FPSO. A reescrita fecha essas brechas e torna única a inferência de falha de compensação de lastro.
- **Fairlead mostra contato excêntrico, folga anormal e deformação na região de apoio enquanto se avalia um desvio de posição. Que critério estrutural específico precisa entrar nessa interpretação?**
  - gabarito: Capacidade remanescente do caminho de carga.
  - reescrita (reprovada): Na interpretação de um desvio de posição como condição degradada de station keeping, contato excêntrico, folga anormal e deformação no fairlead indicam alteração do caminho de carga. Além do offset instantâneo, qual critério estrutural de margem da ancoragem deve ser avaliado? → Capacidade remanescente dos componentes do caminho de carga.
  - correto; critérios ajustados ou em falha: unicidade, suficiencia, clareza; O gabarito é tecnicamente defensável, mas o enunciado original abre espaço para vários critérios locais do fairlead igualmente plausíveis. A reescrita fecha o escopo para a interpretação do desvio como perda de margem estrutural da ancoragem.

