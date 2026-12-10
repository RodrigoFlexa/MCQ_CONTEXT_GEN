#!/usr/bin/env bash
# Dificuldade cognitiva v3 no banco final (experimento_ab/dificuldade_v3.py, prompt prompts/dificuldade_v3.md).
# Quatro dimensões (conhecimento, inferência, sistemas, generalista; 0 a 2) e o nível de um profissional de FPSO,
# comparados com a rubrica antiga e com a dificuldade empírica do painel.
#
# Uso: bash pipeline/qa_research/rodar_dificuldade_v3.sh [--amostra N] [--workers N] [--banco PASTA]
#   --amostra N   amostra estratificada por tipo (teste rápido); sem a opção, o banco inteiro
#   --banco PASTA banco a classificar (padrão: petroquest_banco_v1, 3.813 questões). Banco v3:
#                 --banco pipeline/qa_research/relatorios/petroquest_banco_v3 (refaz depois as métricas do journal)
# Repetir o mesmo comando retoma de onde parou.
set -uo pipefail
export PYTHONUTF8=1
qa_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)"
cd -- "$qa_root"
py="${DOCUMENT_PYTHON:-$qa_root/.venv-documento/bin/python}"
if [[ ! -x "$py" ]]; then
    py="$qa_root/venv/bin/python"
    if [[ ! -x "$py" ]]; then py="$(command -v python3)"; fi
fi

banco="pipeline/qa_research/relatorios/petroquest_banco_v1"
args=("$@")
for ((i = 0; i < ${#args[@]}; i++)); do
    if [[ "${args[$i]}" == "--banco" && -n "${args[$((i + 1))]:-}" ]]; then banco="${args[$((i + 1))]%/}"; fi
done
pasta="$banco/dificuldade_v3_1"
for ((i = 0; i < ${#args[@]}; i++)); do
    if [[ "${args[$i]}" == "--amostra" && -n "${args[$((i + 1))]:-}" && "${args[$((i + 1))]}" != "0" ]]; then
        pasta="${pasta}_amostra${args[$((i + 1))]}"
    fi
done

st=0
for t in 1 2 3; do
    echo "[$(date +%H:%M:%S)] dificuldade v3 (tentativa $t)"
    "$py" -u -m pipeline.qa_research.experimento_ab.dificuldade_v3 "$@"
    st=$?
    [[ $st -eq 0 ]] && break
    [[ $st -eq 2 ]] || break
    sleep 20
done

if [[ $st -eq 0 && "$banco" == *petroquest_banco_v3 ]]; then
    "$py" -u -m pipeline.qa_research.experimento_ab.metricas_journal || st=1
fi

echo
if [[ $st -eq 0 ]]; then
    echo "O código acabou de rodar no terminal 🙂"
else
    echo "A execução terminou com pendências (código $st). Repita o mesmo comando para continuar."
fi
echo "Relatório:"
echo "  cat $pasta/DIFICULDADE_V3.md"
echo "Enviar os resultados:"
if [[ "$banco" == *petroquest_banco_v3 ]]; then
    echo "  bash pipeline/qa_research/enviar_resultados.sh $banco \"Resultados: dificuldade cognitiva do banco v3\""
else
    echo "  bash pipeline/qa_research/enviar_resultados.sh $pasta \"Resultados: dificuldade cognitiva v3\""
fi
echo "Na sua máquina:"
echo "  git pull --ff-only origin codex/qa-evidencias-verificadas"
exit $st
