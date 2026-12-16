# Deployment guide: ComfyUI + MiniMax H3 2-step DWD on the A9 Mega 395

Environment baseline recorded with the [H3 2-step DWD benchmark](./minimax-h3-2step-395.md). All packages come from official sources; the path `/mnt/Data` is a data drive, because the system disk holds only about 26 GB.

| Layer | Recorded version |
| --- | --- |
| System | Ubuntu 26.04.1 LTS (OEM kernel on the tested unit) |
| Hardware | A9 Mega 395, Ryzen AI Max+ 395, Radeon 8060S (gfx1151), 128 GB unified memory |
| ROCm | 10.0 (system package); wheel reports HIP 7.2 — the version difference is expected |
| Python | 3.13 (cp313 wheel required) |
| PyTorch | 2.14.1+rocm7.2, torchvision 0.29.1+rocm7.2 |
| Framework | ComfyUI 0.47.0 (requires ≥ 0.45) |
| Plugin | ComfyUI-piFlow v1.4.2 (11 registered nodes) |
| Install root | `/mnt/Data/ComfyUI` and `/mnt/Data/ComfyUI-venv` |

## Step 1: ROCm 10.0 core-only install

The system does not ship ROCm preinstalled. Download the AMD official runfile installer from `repo.radeon.com`, install core components only, and target `gfx1151`.

```bash
# 0. Download the official AMD installer (repo.radeon.com, several hundred MB)
wget https://repo.radeon.com/rocm/installer/rocm-runfile-installer/rocm-rel-10.0/rocm-installer-10.0.0-4.run

# 1. Detect architecture and validate dependencies
bash rocm-installer-10.0.0-4.run gfx=show
bash rocm-installer-10.0.0-4.run deps=validate rocm

# 2. Core components only, installed to /mnt/Data, gfx1151 target
bash rocm-installer-10.0.0-4.run rocm \
  target=/mnt/Data/rocm \
  compo=core,core-dev,dev-tools gfx=gfx1151

# 3. Verify: rocminfo output contains gfx1151
find /mnt/Data/rocm -name rocminfo
$(find /mnt/Data/rocm -name rocminfo | head -1) | grep -i gfx1151

# 4. Register libraries and environment
export ROCM_PATH=/mnt/Data/rocm/rocm
echo /mnt/Data/rocm/rocm/lib | sudo tee /etc/ld.so.conf.d/rocm-10.conf
sudo ldconfig
```

Scope: `core`, `core-dev`, `dev-tools` only; the full ROCm package set was not installed. The system ROCm 10.0 versus wheel HIP 7.2 numbering difference is normal on this stack.

## Step 2: Python 3.13 venv and ROCm PyTorch

```bash
# 1. Isolated virtual environment (do not write the interpreter absolute path)
mkdir -p /mnt/Data
python3.13 -m venv /mnt/Data/ComfyUI-venv
source /mnt/Data/ComfyUI-venv/bin/activate

# 2. Official ROCm PyTorch wheels
pip install torch==2.14.1+rocm7.2 torchvision==0.29.1+rocm7.2 \
  --index-url https://download.pytorch.org/whl/rocm7.2

# 3. Critical check: GPU must be visible
python -c "import torch; print(torch.__version__, \
  torch.cuda.is_available(), torch.cuda.get_device_name(0))"
# Expected: 2.14.1+rocm7.2  True  AMD Radeon 8060S
```

Notes: Python must be 3.13 (cp313 wheel); on ROCm 10.0 the cuda / triton backends are disabled by default while hip / eager remain usable; keep models on `/mnt/Data`.

## Step 3: ComfyUI and the piFlow plugin

```bash
# 1. Clone main program and plugin from GitHub official repos
git clone https://github.com/comfyanonymous/ComfyUI /mnt/Data/ComfyUI
cd /mnt/Data/ComfyUI
pip install -r requirements.txt          # PyPI official

git clone https://github.com/Lakonik/ComfyUI-piFlow \
  custom_nodes/ComfyUI-piFlow

# 2. Registration check: ModelSamplingPiFlow / DWD Decode / pi-Flow Scheduler
# piFlow v1.4.2 registers 11 nodes; /object_info reports 1113 nodes total
```

### AMD-route mandatory adaptations

| # | Item | Change | Reason |
| --- | --- | --- | --- |
| 1 | Text encoder | NVFP4 → int8_convrot | NVFP4 is a Blackwell-specific format; non-Blackwell ROCm cannot consume it |
| 2 | Attention | SolAttn → built-in BlockSparseAttention | Uses ComfyUI's native implementation; no extra plugin |
| 3 | DWD adapter | 4step → 2step | Only the 2step variant installed; fill both adapter slots with 2step; main model and adapter revisions must match |

## Step 4: Download the five model files (~50.0 GiB)

Source: Hugging Face official (`huggingface.co/Comfy-Org/MiniMax-H3` and `Lakonik/pi-H3`); gated models require accepting the license on the HF web page first.

| Role | Filename | Size | Target directory (under `models/`) |
| --- | --- | ---: | --- |
| Main model | `minimax_h3_fl2va_pruned_int8_convrot.safetensors` | 19.53 GiB | `diffusion_models/` |
| 2-step adapter | `pi_h3_2step_dwd_adapter_int8_convrot.safetensors` | 2.04 GiB | `loras/` |
| Text encoder | `qwen3vl_32b_minimax_h3_int8_convrot.safetensors` | ~25 GB | `text_encoders/` |
| Video VAE | `minimax_h3_video_vae_int8_convrot.safetensors` | 2.62 GiB | `vae/` |
| Audio VAE | `minimax_h3_audio_vae_fp32.safetensors` | 0.56 GiB | `vae/` |

```bash
# Xet acceleration from PyPI official
pip install -U huggingface_hub hf-xet

# hf CLI shows a progress bar; no extra script needed
hf download Comfy-Org/MiniMax-H3 <filename> \
  --local-dir /mnt/Data/ComfyUI/models/<subdirectory>
```

The running 1312×736 tier used the `pi_h3_1_5_2step` adapter variant; a 4step copy may also sit in `loras/` but was not used in the 2-step measurements.

## Step 5: Start the service and verify

```bash
# Background service on port 8188; log to /mnt/Data/comfyui_run.log
cd /mnt/Data/ComfyUI && nohup /mnt/Data/ComfyUI-venv/bin/python main.py \
  --listen 0.0.0.0 --port 8188 > /mnt/Data/comfyui_run.log 2>&1 < /dev/null & disown

# 1. system_stats returns GPU and system information
curl -s http://127.0.0.1:8188/system_stats

# 2. /view returns HTTP 200 for an input image
curl -s -o /dev/null -w "%{http_code}" \
  "http://127.0.0.1:8188/view?filename=<name>&type=input"

# 3. Browser canvas: http://127.0.0.1:8188 (use this machine's IP:8188 from another device)
```

Verification checklist: `system_stats` reports the GPU; `/view` returns 200; the canvas loads in the browser; `tail -f /mnt/Data/comfyui_run.log` shows no errors.

## Runtime notes from the test session

- Scheduler `[2, 0, 0.93, 0.6]`, cfg=1, euler; do not reuse the old KJ-Sol workflow.
- First/last frames are soft references; they do not hard-overwrite output frames.
- The DWD path emits RGB at the last step; the video VAE decode is skipped; audio goes through the audio VAE at 32 kHz stereo and shares the MP4 container at 24 fps.
- Known trade-off of skipping video VAE: minor end-frame deviation; no quality evaluation was recorded in this module.

## Related pages

- [H3 2-step DWD benchmark report](./minimax-h3-2step-395.md)
- [Video-generation module index](../README.md)
- [Setup and download scripts](../../../scripts/README.md) — LLM-oriented scripts; the video stack above is installed independently
