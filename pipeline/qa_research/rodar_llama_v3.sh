#!/usr/bin/env bash
# Respostas dos modelos Llama às questões do banco final v3 (petroquest_banco_v3, sem e com documento), com vLLM em
# UMA GPU da DL-28 (tensor parallel 1). O juiz roda depois no servidor (avaliar-externos).
#
# Uso (na raiz do repositório MCQ_CONTEXT_GEN, na DL-28):
#   GPUS=2 bash pipeline/qa_research/rodar_llama_v3.sh                       # 8B e 70B
#   GPUS=2 bash pipeline/qa_research/rodar_llama_v3.sh llama-3-1-8b          # só um modelo
#   GPUS=2 TESTE=20 bash pipeline/qa_research/rodar_llama_v3.sh llama-3-1-8b # teste rápido (grava em <modelo>_teste.*)
#   GPUS=2 MEMORIA=0.95 EXTRA="--eager --kv-cache-dtype fp8" bash pipeline/qa_research/rodar_llama_v3.sh llama-3-3-70b
# Variáveis: GPUS (obrigatória, uma GPU livre), MEMORIA (padrão 0.92), PY (python do ambiente com vLLM),
# FORCAR=1 (usa a GPU mesmo com processo de outro usuário), EXTRA (opções a mais para o responder_vllm.py). Repetir o comando continua de onde parou.
# Saída: pipeline/qa_research/relatorios/respostas_externas/banco_v3/<modelo>.jsonl e .meta.json
set -uo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.."
gpu="${GPUS:-}"
if [[ ! "$gpu" =~ ^[0-9]+$ ]]; then
    echo "Defina GPUS com UMA GPU livre (ex.: GPUS=2). Veja nvidia-smi."; exit 1
fi
# GPU compartilhada: só começa se não houver processo de computação de ninguém nem memória em uso nela
procs="$(nvidia-smi -i "$gpu" --query-compute-apps=pid,process_name,used_memory --format=csv,noheader)"
usada="$(nvidia-smi -i "$gpu" --query-gpu=memory.used --format=csv,noheader,nounits | tr -d ' ')"
if [[ -n "$procs" || "${usada:-99999}" -ge 1024 ]]; then
    echo "GPU $gpu ocupada (${usada} MiB em uso):"; echo "$procs"
    # FORCAR=1: usar mesmo assim (uso pequeno de outro usuário, com autorização); MEMORIA precisa caber no que sobra
    [[ "${FORCAR:-}" == 1 ]] || { echo "Escolha outra GPU livre (ou FORCAR=1, se autorizado)."; exit 1; }
    echo "FORCAR=1: seguindo na GPU $gpu."
fi
export CUDA_VISIBLE_DEVICES="$gpu"
export PYTHONUTF8=1 VLLM_WORKER_MULTIPROC_METHOD=spawn
# o amostrador do FlashInfer compila na hora com o nvcc do sistema (CUDA 11.5 na DL-28) e falha; usa o do PyTorch
export VLLM_USE_FLASHINFER_SAMPLER=0
# vLLM 0.28 + flashinfer 0.6 no Python 3.10: desativa flashinfer.comm (ver vllm_compat/sitecustomize.py)
export PYTHONPATH="$PWD/pipeline/qa_research/experimento_ab/vllm_compat${PYTHONPATH:+:$PYTHONPATH}"
py="${PY:-python}"
# o FP8 do 70B compila kernels com o NVRTC do CUDA 13 que vem no venv (pip), fora do caminho padrão de bibliotecas
cu13="$("$py" -c 'import site; print(site.getsitepackages()[0])' 2>/dev/null)/nvidia/cu13/lib"
[[ -d "$cu13" ]] && export LD_LIBRARY_PATH="$cu13${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
memoria="${MEMORIA:-0.92}"
if [[ $# -gt 0 ]]; then modelos=("$@"); else modelos=(llama-3-1-8b llama-3-3-70b); fi

echo "GPU: $CUDA_VISIBLE_DEVICES | memória reservada: $memoria | extra: ${EXTRA:-}"
nvidia-smi --query-gpu=index,name,memory.used,memory.total --format=csv -i "$gpu" || true
for m in "${modelos[@]}"; do
    echo "[$(date '+%F %T')] $m"
    extra=(--banco v3 --tp 1 --memoria "$memoria")
    [[ -n "${TESTE:-}" ]] && extra+=(--limite "$TESTE")
    # shellcheck disable=SC2206
    [[ -n "${EXTRA:-}" ]] && extra+=(${EXTRA})
    "$py" -u pipeline/qa_research/experimento_ab/responder_vllm.py "$m" "${extra[@]}" || {
        echo "[$(date '+%F %T')] Falhou em $m. Repita o mesmo comando para continuar."; exit 2; }
    echo "[$(date '+%F %T')] $m concluído"
done

echo
echo "Resultados:"
for m in "${modelos[@]}"; do
    echo "  cat pipeline/qa_research/relatorios/respostas_externas/banco_v3/$m${TESTE:+_teste}.meta.json"
done
