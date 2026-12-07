#!/usr/bin/env bash
# Experimento A/B da geração de questões (pipeline/qa_research/experimento_ab/README.md).
#   2x2: documento (antigo x refinado) x unidade de contexto (janela de 3 blocos x capítulo), gerador v21,
#   deduplicação incremental calibrada, avaliação com/sem contexto (GPT-4.1 Nano/Mini/4.1) e sustentação.
#
# Uso: bash pipeline/qa_research/rodar_experimento_ab.sh [etapa] [--experimento <pasta>] [--workers N]
#   tudo (padrão)        preparar -> calibracao -> geracao -> avaliacao -> comparacao
#   plano                mostra o que será feito, sem chamadas de API
#   calibracao | geracao | avaliacao | comparacao   só a etapa indicada
#   sustentacao <BRAÇO>  etapa 4 no braço vencedor (ex.: B): checagem de sustentação, avaliação e comparação
#   saturacao <BRAÇO>    rodadas extras por foco até saturar (ex.: D -> D_sat), avaliação e comparação
#   v22 <BRAÇO>          gerador v22 com os documentos e o inventário do braço (ex.: B -> B_v22), avaliação e
#                        comparação; opções --max-rodadas (padrão 5), --paciencia (1) e --onda (4)
#   v23 <BRAÇO>          gerador v23 (exemplos fixos de boas e ruins, resposta padrão, sem eliminação, mais decisão
#                        e procedimento, auditor v23) -> <BRAÇO>_v23; avaliação; painel de dificuldade (GPT-5 mini e
#                        GPT-5.4 sem contexto) em <BRAÇO>, <BRAÇO>_v22 e <BRAÇO>_v23; comparação
#   painel <BRAÇO>       só o painel de dificuldade de um braço já avaliado, e a comparação
#   completo             gerador v23 nos 37 documentos restantes (inventário de outubro), geração de conceitos
#                        (nomeação de termo técnico) e geração variada (conceito, mecanismo e consequência com
#                        exemplos externos) nos 40 documentos e, em seguida, o dataset
#                        final v2 (só gabaritos totalmente sustentados) avaliado com resposta de até 20 palavras por
#                        GPT-4.1 Nano/Mini/4.1, GPT-5 nano/mini/5 e GPT-5.4 (referência); opção --docs-simultaneos (6)
#   v23c | conceitos | variada | final2   só uma das partes do completo
#   tipos                decisão, diagnóstico e procedimento, cada um numa geração separada nos 40 documentos
#                        (exemplos de forma externos), depois o dataset final v2 (só as novas são avaliadas) e a
#                        rubrica de dificuldade do especialista
#   banco                banco final: poda, revisão de unicidade das questões que o GPT-5 erra e teto por tópico
#                        (petroquest_banco_v1/BANCO.md e banco.jsonl)
#   ablacao              ablação da geração v2: 1000 vagas do banco final, 7 braços (naive_vaga, documentos, regras_vaga,
#                        documentos + regras, sem retroalimentação, sem datasets externos, completo); naive e regras
#                        geram uma questão por chamada (as versões em lote por tópico ficam como referência);
#                        taxa de aceite e vocabulário (ablacao_geracao_v2)
#   final3               geração final v3 nos 40 contextos finais (relatorios/contextos_finais_v1): retroalimentação
#                        sem memória + datasets externos + convertidas em metade das chamadas, todos os blocos como
#                        foco, cada um visitado até saturar (teto --visitas 10, --paciencia 3), auditor, sustentação,
#                        deduplicação entre as válidas a cada visita, banco
#                        (geracao_final_v3/BANCO.md e banco.jsonl); retomável
#   atalho3              calibração do atalho do auditor (300 reprovadas por atalho x 300 válidas, sem contexto,
#                        GPT-4.1 Mini e GPT-5 mini), poucos minutos (calibracao_atalho_v3/ATALHO.md)
#   reparo3              conserto das reprovadas por um único defeito (atalho, várias respostas ou gabarito não
#                        sustentado), de todas as origens; só as ainda não consertadas
#   loops3               loops que completam a geração final v3 na mesma deduplicação: um tipo por loop (conceito,
#                        mecanismo, consequência, diagnóstico), compostas (dois blocos distantes), questões manuais
#                        e loop de gestão (1.1 e 8.4); --loops escolhe quais, ex.: --loops procedimento,decisao
#                        (geracao_final_v3/LOOPS.md); se o banco3 já rodou, os exemplos usam a revisão final
#   banco3               banco final v3: um representante por conhecimento, avaliação com e sem contexto (5 modelos),
#                        revisão de unicidade de todas e substituição do reprovado (--rodadas 3)
#                        (petroquest_banco_v3/BANCO.md e banco.jsonl)
#   completo3            final3 -> reparo3 -> banco3 -> loops3 -> reparo3 -> banco3, em sequência
#   verif3amostra        calibração do refinamento final: 200 questões sorteadas, só a decisão (VERIFICACAO.md)
#   verif3               verificação final do banco v3 (depois do completo3): respostas alternativas sem gabarito,
#                        busca nos corpora técnicos, decisão (manter, aceitar até 3 respostas, reescrever,
#                        descartar), reescritas de volta à avaliação e à revisão, rejulgamento (--rodadas 4)
#   ablacao3             ablação v3: escada cumulativa (naive, + regras, + documentos, + externos, + retro), sem
#                        poda; validade, quase-duplicatas, diversidade e dificuldade (ablacao_geracao_v3)
#   ablacao3retro        ablação v3, só as duas variantes da retroalimentação sem memória (com e sem datasets
#                        externos), na mesma pasta; a dificuldade amplia a amostra e o relatório inclui todas
#   externos             juiz padrão sobre as respostas dos modelos Llama geradas na DL-28 (rodar_llama_dl28.sh)
#   rubrica              só a classificação pela rubrica do especialista (petroquest_final_v2/rubrica/RUBRICA.md)
#   final                dataset final único (v23 se pronto + v22 + antigo filtrado), avaliado de uma vez
#   limite [N]           experimento do limite de palavras na resposta (padrão 20), amostra de 300 questões
#   antigo               banco antigo: gabarito curto + auditor v23 nas 2156 sustentadas, benchmark_gap e painel
# Uma trava impede duas execuções no mesmo braço; antes de repetir após interromper, encerre o processo antigo
# (pkill -f experimento_ab).
# Repetir o mesmo comando retoma de onde parou; nada concluído é refeito. Falhas isoladas são tentadas de novo
# automaticamente (até 3 vezes por etapa).
set -uo pipefail
export PYTHONUTF8=1
qa_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
cd -- "$qa_root"
py="${DOCUMENT_PYTHON:-$qa_root/.venv-documento/bin/python}"
if [[ ! -x "$py" ]]; then
    py="$qa_root/venv/bin/python"
    if [[ ! -x "$py" ]]; then py="$(command -v python3)"; fi
fi

etapa="tudo"
if [[ $# -gt 0 && "$1" != --* ]]; then etapa="$1"; shift; fi
braco_sust=""
if [[ "$etapa" == "limite" && $# -gt 0 && "$1" != --* ]]; then braco_sust="$1"; shift; fi
if [[ "$etapa" == "sustentacao" || "$etapa" == "saturacao" || "$etapa" == "v22" || "$etapa" == "v23" || "$etapa" == "painel" ]]; then
    braco_sust="${1:-}"
    if [[ -z "$braco_sust" || "$braco_sust" == --* ]]; then echo "Uso: ... $etapa <braço, ex.: B ou D_sat>"; exit 1; fi
    shift
fi
exp="pipeline/qa_research/relatorios/experimento_ab_v1"
comuns=()
while [[ $# -gt 0 ]]; do
    case "$1" in
        --experimento) exp="$2"; shift 2 ;;
        --workers) comuns+=(--workers "$2"); shift 2 ;;
        --max-rodadas) comuns+=(--max-rodadas "$2"); shift 2 ;;
        --paciencia) comuns+=(--paciencia "$2"); shift 2 ;;
        --onda) comuns+=(--onda "$2"); shift 2 ;;
        --docs-simultaneos) comuns+=(--docs-simultaneos "$2"); shift 2 ;;
        --visitas) comuns+=(--visitas "$2"); shift 2 ;;
        --loops) comuns+=(--loops "$2"); shift 2 ;;
        --rodadas) comuns+=(--rodadas "$2"); shift 2 ;;
        *) echo "Opção desconhecida: $1"; exit 1 ;;
    esac
done
comuns+=(--experimento "$exp")

# Disco do Windows (C:), onde fica o disco virtual do WSL: com ele cheio o desktop trava e arquivos se corrompem.
# Abaixo de MIN_LIVRE_GB a execução é interrompida (as unidades concluídas ficam salvas; basta repetir o comando).
MIN_LIVRE_GB="${MIN_LIVRE_GB:-2}"
livre_c_gb() {
    [[ -d /mnt/c ]] || { echo 999; return; }
    local v; v=$(df --output=avail -B1G /mnt/c 2>/dev/null | tail -1 | tr -d ' ')
    [[ "$v" =~ ^[0-9]+$ ]] && echo "$v" || echo 999
}
espaco_ok() {
    local l; l=$(livre_c_gb)
    if (( l < MIN_LIVRE_GB )); then
        echo "[disco] C: com ${l} GB livres (mínimo ${MIN_LIVRE_GB} GB): libere espaço no Windows antes de continuar."
        return 1
    fi
}

rodar() {   # rodar <rótulo> <comando python...>; status 2 = falhas isoladas -> tenta de novo (até 10 vezes: cada
            # tentativa avança, e a unidade que falha de novo por resposta inválida sai do caminho na seguinte)
    local rotulo="$1"; shift
    local st=0
    espaco_ok || return 3
    for t in $(seq 1 10); do
        echo "[$(date +%H:%M:%S)] $rotulo (tentativa $t; C: com $(livre_c_gb) GB livres)"
        # vigia: encerra o processo se o C: ficar abaixo do mínimo durante a execução (o Python segue em primeiro
        # plano, então Ctrl+C continua funcionando)
        ( while sleep 60; do
              if ! espaco_ok >/dev/null; then
                  echo "[disco] C: abaixo de ${MIN_LIVRE_GB} GB livres: interrompendo para não corromper arquivos."
                  pkill -TERM -f "pipeline.qa_research.experimento_ab" 2>/dev/null
                  break
              fi
          done ) &
        local vigia=$!
        "$py" -u -m pipeline.qa_research.experimento_ab "$@" "${comuns[@]}"
        st=$?
        kill "$vigia" 2>/dev/null; wait "$vigia" 2>/dev/null
        espaco_ok || return 3
        [[ $st -eq 0 ]] && return 0
        [[ $st -eq 2 ]] || return $st
        sleep 20
    done
    return $st
}

duas_filas() {   # duas_filas <comando> : A->C e B->D em paralelo (C e D reaproveitam o inventário de A e B)
    local cmd="$1"
    ( rodar "$cmd A" "$cmd" --braco A && rodar "$cmd C" "$cmd" --braco C ) 2>&1 | sed -u 's/^/[A,C] /' &
    local p1=$!
    ( rodar "$cmd B" "$cmd" --braco B && rodar "$cmd D" "$cmd" --braco D ) 2>&1 | sed -u 's/^/[B,D] /' &
    local p2=$!
    local s1=0 s2=0
    wait $p1 || s1=$?
    wait $p2 || s2=$?
    [[ $s1 -eq 0 && $s2 -eq 0 ]]
}

fim_erro() {
    echo
    echo "Etapa '$1' não terminou. As unidades concluídas estão salvas; repita o mesmo comando para continuar:"
    echo "  bash pipeline/qa_research/rodar_experimento_ab.sh $etapa ${braco_sust} --experimento $exp"
    echo "Falhas registradas: $exp/bracos/*/falhas/ e $exp/calibracao/falhas/"
    exit 2
}

set -o pipefail
case "$etapa" in
    plano)
        "$py" -m pipeline.qa_research.experimento_ab plano "${comuns[@]}"; exit $? ;;
    tudo|calibracao|geracao|avaliacao|comparacao|sustentacao|saturacao|v22|v23|painel|antigo|final|limite|completo|v23c|conceitos|variada|final2|tipos|rubrica|banco|ablacao|ablacao3|ablacao3retro|final3|atalho3|reparo3|loops3|banco3|completo3|verif3|verif3amostra|externos) ;;
    *) echo "Etapa desconhecida: $etapa"; exit 1 ;;
esac

if [[ "$etapa" == "tudo" || "$etapa" == "calibracao" ]]; then
    rodar "preparar documentos" preparar || fim_erro preparar
    rodar "etapa 0: calibração da deduplicação" calibrar || fim_erro calibracao
fi
if [[ "$etapa" == "tudo" || "$etapa" == "geracao" ]]; then
    rodar "preparar documentos" preparar || fim_erro preparar
    echo "== Geração dos braços A..D (duas filas em paralelo)"
    duas_filas gerar || fim_erro geracao
fi
if [[ "$etapa" == "tudo" || "$etapa" == "avaliacao" ]]; then
    echo "== Avaliação dos braços A..D (duas filas em paralelo)"
    duas_filas avaliar || fim_erro avaliacao
fi
if [[ "$etapa" == "sustentacao" ]]; then
    rodar "etapa 4: sustentação em $braco_sust" sustentacao --braco "$braco_sust" || fim_erro sustentacao
    rodar "avaliar ${braco_sust}_sust" avaliar --braco "${braco_sust}_sust" || fim_erro sustentacao
fi
if [[ "$etapa" == "saturacao" ]]; then
    rodar "saturação por foco em $braco_sust" saturar --braco "$braco_sust" || fim_erro saturacao
    rodar "avaliar ${braco_sust}_sat" avaliar --braco "${braco_sust}_sat" || fim_erro saturacao
fi
if [[ "$etapa" == "v22" ]]; then
    rodar "gerador v22 a partir de $braco_sust" v22 --braco "$braco_sust" || fim_erro v22
    rodar "avaliar ${braco_sust}_v22" avaliar --braco "${braco_sust}_v22" || fim_erro v22
fi
if [[ "$etapa" == "v23" ]]; then
    rodar "gerador v23 a partir de $braco_sust" v23 --braco "$braco_sust" || fim_erro v23
    rodar "avaliar ${braco_sust}_v23" avaliar --braco "${braco_sust}_v23" || fim_erro v23
    for b in "$braco_sust" "${braco_sust}_v22" "${braco_sust}_v23"; do
        if [[ -f "$exp/avaliacao/$b/rodada_concluida.json" ]]; then
            rodar "painel de dificuldade em $b" painel --braco "$b" || fim_erro v23
        fi
    done
fi
if [[ "$etapa" == "painel" ]]; then
    rodar "painel de dificuldade em $braco_sust" painel --braco "$braco_sust" || fim_erro painel
fi
if [[ "$etapa" == "limite" ]]; then
    rodar "limite de ${braco_sust:-20} palavras" limite --palavras "${braco_sust:-20}" || fim_erro limite
fi
if [[ "$etapa" == "final" ]]; then
    rodar "dataset final: montagem, avaliação, painel e relatório" final || fim_erro final
fi
if [[ "$etapa" == "completo" || "$etapa" == "v23c" ]]; then
    rodar "gerador v23 nos 37 documentos restantes" v23-completo || fim_erro v23c
fi
if [[ "$etapa" == "completo" || "$etapa" == "conceitos" ]]; then
    rodar "geração de conceitos nos 40 documentos" conceitos || fim_erro conceitos
fi
if [[ "$etapa" == "completo" || "$etapa" == "variada" ]]; then
    rodar "geração variada (conceito, mecanismo, consequência) nos 40 documentos" variada || fim_erro variada
fi
if [[ "$etapa" == "tipos" ]]; then
    rodar "gerações por tipo (decisão, diagnóstico, procedimento) nos 40 documentos" tipos || fim_erro tipos
fi
if [[ "$etapa" == "completo" || "$etapa" == "final2" || "$etapa" == "tipos" ]]; then
    rodar "dataset final v2: montagem, sustentação, avaliação (20 palavras) e relatório" final-v2 || fim_erro final2
fi
if [[ "$etapa" == "tipos" || "$etapa" == "rubrica" ]]; then
    rodar "dificuldade pela rubrica do especialista" rubrica || fim_erro rubrica
fi
if [[ "$etapa" == "banco" ]]; then
    rodar "banco final: poda, revisão de unicidade e teto por tópico" banco || fim_erro banco
fi
if [[ "$etapa" == "externos" ]]; then
    rodar "juiz sobre as respostas dos modelos Llama" avaliar-externos || fim_erro externos
fi
if [[ "$etapa" == "ablacao" ]]; then
    # chamadas independentes (uma questão por vaga): 24 em paralelo por padrão; um --workers explícito prevalece
    rodar "ablação da geração v2 (naive e regras por vaga; os demais braços são retomados)" ablacao --workers 24 || fim_erro ablacao
fi
if [[ "$etapa" == "ablacao3" ]]; then
    # escada cumulativa sem poda (naive, + regras, + documentos, + externos, + retroalimentação): 960 chamadas por
    # configuração em 6 ondas, auditoria e sustentação, quase-duplicatas, dificuldade numa amostra; retomável
    rodar "ablação v3: escada cumulativa de módulos" ablacao-v3 --workers 24 || fim_erro ablacao3
fi
if [[ "$etapa" == "atalho3" ]]; then
    rodar "calibração do atalho do auditor" atalho-v3 --workers 16 || fim_erro atalho3
fi
if [[ "$etapa" == "final3" || "$etapa" == "completo3" ]]; then
    # 1 chamada do gerador por bloco foco e visita, em ondas (geração, auditoria e sustentação por onda); retomável
    rodar "geração final v3 nos 40 contextos finais" final-v3 --workers 24 || fim_erro final3
fi
if [[ "$etapa" == "reparo3" || "$etapa" == "completo3" ]]; then
    rodar "conserto das reprovadas por um único defeito" final-v3-loops --loops reparo --workers 24 || fim_erro reparo3
fi
if [[ "$etapa" == "banco3" || "$etapa" == "completo3" ]]; then
    # respostas e juiz por questão (5 modelos x 2 condições) e uma revisão por questão; retomável e incremental
    rodar "banco final v3: avaliação e revisão de unicidade de todas as questões" banco-v3 --workers 16 || fim_erro banco3
fi
if [[ "$etapa" == "loops3" || "$etapa" == "completo3" ]]; then
    # loops em sequência, cada um com a deduplicação deixada pelos anteriores; exemplos com a revisão final; retomável
    rodar "geração final v3: loops por tipo, compostas, manuais e gestão" final-v3-loops --workers 24 || fim_erro loops3
fi
if [[ "$etapa" == "completo3" ]]; then
    rodar "conserto das reprovadas dos loops" final-v3-loops --loops reparo --workers 24 || fim_erro reparo3
    rodar "banco final v3 com os loops (só as novas são pagas)" banco-v3 --workers 16 || fim_erro banco3
fi
if [[ "$etapa" == "verif3amostra" ]]; then
    rodar "calibração do refinamento final (200 questões)" verificacao-v3 --calibracao 200 --workers 16 || fim_erro verif3amostra
fi
if [[ "$etapa" == "verif3" ]]; then
    # 3 chamadas por questão (alternativas, decisão, juiz) e busca local nos índices; reescritas pagam auditor,
    # sustentação, avaliação e revisão; retomável e incremental
    rodar "verificação final do banco v3: gabarito, respostas aceitas e reescritas" verificacao-v3 --workers 16 || fim_erro verif3
fi
if [[ "$etapa" == "ablacao3retro" ]]; then
    # retroalimentação v2 sem memória do documento, com e sem datasets externos: 960 chamadas cada, em 6 ondas
    # (geração, auditoria e sustentação por onda); retomável
    rodar "ablação v3: retroalimentação sem memória (com e sem externos)" ablacao-v3 --workers 24 \
        --configs retro_sem_memoria,retro_sem_memoria_sem_externos || fim_erro ablacao3retro
fi
if [[ "$etapa" == "antigo" ]]; then
    # 2 chamadas por questão (2156 questões): 16 em paralelo por padrão; um --workers explícito prevalece
    rodar "banco antigo: gabarito curto + auditor v23" antigo --workers 16 || fim_erro antigo
    rodar "banco antigo: benchmark_gap" avaliar-antigo || fim_erro antigo
    rodar "banco antigo: painel de dificuldade" painel --avaliacao pipeline/qa_research/relatorios/benchmark_gap_antigo_filtrado_v1 || fim_erro antigo
fi
if [[ "$etapa" == "tudo" || "$etapa" == "comparacao" || "$etapa" == "sustentacao" || "$etapa" == "saturacao" || "$etapa" == "v22" || "$etapa" == "v23" || "$etapa" == "painel" ]]; then
    rodar "comparação" comparar || fim_erro comparacao
fi

echo
echo "O código acabou de rodar no terminal :)"
echo
echo "Resultados:"
echo "  cat $exp/COMPARACAO.md"
echo "  cat $exp/calibracao/CALIBRACAO.md"
echo "Enviar ao GitHub (no servidor):"
if [[ "$etapa" == "limite" ]]; then
    echo "  cat pipeline/qa_research/relatorios/petroquest_final_v1/limite_${braco_sust:-20}/LIMITE.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/petroquest_final_v1 \"Resultados: limite de palavras\""
elif [[ "$etapa" == "externos" ]]; then
    echo "  cat pipeline/qa_research/relatorios/avaliacao_externos/QUALIDADE.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/avaliacao_externos \"Resultados: juiz nos modelos Llama\""
elif [[ "$etapa" == "atalho3" ]]; then
    echo "  cat pipeline/qa_research/relatorios/calibracao_atalho_v3/ATALHO.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/calibracao_atalho_v3 \"Resultados: calibração do atalho\""
elif [[ "$etapa" == "final3" || "$etapa" == "loops3" || "$etapa" == "reparo3" ]]; then
    echo "  cat pipeline/qa_research/relatorios/geracao_final_v3/BANCO.md"
    echo "  cat pipeline/qa_research/relatorios/geracao_final_v3/LOOPS.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/geracao_final_v3 \"Resultados: geração final v3 ($etapa)\""
elif [[ "$etapa" == "verif3amostra" ]]; then
    echo "  cat pipeline/qa_research/relatorios/petroquest_banco_v3/VERIFICACAO.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/petroquest_banco_v3 \"Resultados: calibração do refinamento final\""
elif [[ "$etapa" == "verif3" ]]; then
    echo "  cat pipeline/qa_research/relatorios/petroquest_banco_v3/BANCO.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/petroquest_banco_v3 \"Resultados: verificação final do banco v3\""
elif [[ "$etapa" == "banco3" || "$etapa" == "completo3" ]]; then
    echo "  cat pipeline/qa_research/relatorios/geracao_final_v3/LOOPS.md"
    echo "  cat pipeline/qa_research/relatorios/petroquest_banco_v3/BANCO.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/geracao_final_v3 \"Resultados: geração final v3 e loops\""
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/petroquest_banco_v3 \"Resultados: banco final v3\""
elif [[ "$etapa" == "ablacao3" || "$etapa" == "ablacao3retro" ]]; then
    echo "  cat pipeline/qa_research/relatorios/ablacao_geracao_v3/ABLACAO.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/ablacao_geracao_v3 \"Resultados: ablação v3\""
elif [[ "$etapa" == "ablacao" ]]; then
    echo "  cat pipeline/qa_research/relatorios/ablacao_geracao_v2/ABLACAO.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/ablacao_geracao_v2 \"Resultados: ablação da geração v2\""
elif [[ "$etapa" == "banco" ]]; then
    echo "  cat pipeline/qa_research/relatorios/petroquest_banco_v1/BANCO.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/petroquest_banco_v1 \"Resultados: banco final v1\""
elif [[ "$etapa" == "tipos" || "$etapa" == "rubrica" ]]; then
    echo "  cat pipeline/qa_research/relatorios/petroquest_final_v2/QUALIDADE.md"
    echo "  cat pipeline/qa_research/relatorios/petroquest_final_v2/rubrica/RUBRICA.md"
    for t in decisao diagnostico procedimento; do
        echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/geracao_tipo_$t \"Resultados: geração $t\""
    done
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/petroquest_final_v2 \"Resultados: dataset final v2 com tipos e rubrica\""
elif [[ "$etapa" == "completo" || "$etapa" == "v23c" || "$etapa" == "conceitos" || "$etapa" == "variada" || "$etapa" == "final2" ]]; then
    echo "  cat pipeline/qa_research/relatorios/geracao_v23_completo/RELATORIO.md"
    echo "  cat pipeline/qa_research/relatorios/geracao_conceitos/RELATORIO.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/geracao_conceitos \"Resultados: conceitos\""
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/geracao_variada \"Resultados: geração variada\""
    echo "  cat pipeline/qa_research/relatorios/petroquest_final_v2/QUALIDADE.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/geracao_v23_completo \"Resultados: v23 completo\""
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/petroquest_final_v2 \"Resultados: dataset final v2\""
elif [[ "$etapa" == "final" ]]; then
    echo "  cat pipeline/qa_research/relatorios/petroquest_final_v1/QUALIDADE.md"
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/petroquest_final_v1 \"Resultados: dataset final\""
elif [[ "$etapa" == "antigo" ]]; then
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/banco_antigo_filtrado_v1 \"Resultados: banco antigo filtrado\""
    echo "  bash pipeline/qa_research/enviar_resultados.sh pipeline/qa_research/relatorios/benchmark_gap_antigo_filtrado_v1 \"Resultados: avaliação do banco antigo filtrado\""
else
    echo "  bash pipeline/qa_research/enviar_resultados.sh $exp \"Resultados: experimento A/B ($etapa)\""
fi
echo "Na sua máquina:"
echo "  git pull --ff-only origin codex/qa-evidencias-verificadas"
