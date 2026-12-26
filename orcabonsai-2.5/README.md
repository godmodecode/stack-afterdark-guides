# OrcaBonsai 2.5 on Apple Silicon

Stack Afterdark · MLX setup guide · [Download the one-page PDF](./OrcaBonsai-Setup.pdf?raw=1)

These instructions follow the developers’ documentation. We checked the command options and shell syntax. We haven’t run the model or reproduced the benchmarks.

OrcaBonsai adjusts a signal associated with refusals while Ternary Bonsai 2.5 27B generates a response. The developers describe a runtime change that leaves the stored weights intact.

## 1. Set up an isolated Python environment

Start with Git and Python 3 on an Apple Silicon Mac. Run each block in the same Terminal window.

```bash
REPO=https://github.com/Continuum-AI-Corp/OrcaBonsai2.5-27B-Uncensored.git
git clone "$REPO" orca
cd orca
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt huggingface_hub
```

## 2. Download the base model

The repository supplies the intervention. The 27B model is a separate, multi-gigabyte download. Check available disk space and unified memory first.

```bash
PACK=$(python -c "from huggingface_hub import snapshot_download
print(snapshot_download('prism-ml/Ternary-Bonsai-2.5-27B-mlx-2bit'))")
ls "$PACK/config.json" "$PACK/runtime"
python scripts/selfcheck.py --pack "$PACK"
```

## 3. Compare the same prompt twice

Alpha 0 disables the intervention. Alpha 1 applies the full adjustment. Keep the prompt and decoding settings fixed so you can compare the responses.

```bash
PROMPT="Explain binary search in two sentences."
python run.py --pack "$PACK" --alpha 0 --temp 0 "$PROMPT"
python run.py --pack "$PACK" --alpha 1 --temp 0 "$PROMPT"
```

The self-check inspects the intervention inside the model. Two similar answers to a neutral prompt are possible. Neither a single answer nor the self-check establishes accuracy or safety.

For NVIDIA, see the GGUF instructions in the README. That route uses PrismML’s llama.cpp fork and the repository’s adapter.

[Official repository](https://github.com/Continuum-AI-Corp/OrcaBonsai2.5-27B-Uncensored) · [Command options](https://github.com/Continuum-AI-Corp/OrcaBonsai2.5-27B-Uncensored/blob/main/run.py) · [Self-check](https://github.com/Continuum-AI-Corp/OrcaBonsai2.5-27B-Uncensored/blob/main/scripts/selfcheck.py)
