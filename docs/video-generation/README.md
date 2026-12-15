# Video generation benchmarks

Measured text-to-video records for the GEEKOM A9 Mega, published as a separate workload alongside the LLM benchmarks in this repository. This folder adds material; it does not alter the LLM device archives under `docs/A9-Mega-395/` and `docs/A9-Mega-388/`.

## Reports

| Report | Device | Model / pipeline | Measurements |
| --- | --- | --- | ---: |
| [MiniMax H3 2-step DWD benchmark](./benchmarks/minimax-h3-2step-395.md) | A9 Mega 395 (128 GB) | MiniMax H3 FL2VA + piFlow 2-step DWD, ComfyUI 0.47.0 | 8 controlled + 4 repeated samples |
| [Deployment guide](./benchmarks/deployment-guide.md) | A9 Mega 395 | ROCm 10.0 → Python 3.13 → ComfyUI → models → service | — |

## Headline numbers

- 640×480 / 15 s / 362 frames: **136.15 s** with 2-step DWD (0.376 s/frame), flat across 5–20 s clips.
- Controlled before/after on identical frame count: **4.58×** (5 s) and **8.64×** (15 s) faster than the recorded 4-step conventional run.
- Cross-device capability: at 1080P 15 s, only the 128 GB-memory devices (Jetson T5000, A9 Mega 395) complete the job; 24 GB / 32 GB discrete GPUs cannot.

## Scope

- All H3 measurements were recorded on the 395 only, under the stated ComfyUI + piFlow v1.4.2 configuration.
- The cross-device table uses the conventional-pipeline comparison sheet; see the report's scope notes before mixing it with 2-step DWD numbers.
- Output quality, repeated-run statistics, and power profiling are not recorded here; speed figures do not imply quality equivalence.
- Preliminary A9 Mega 388 creative records (Zimage-turbo images; Wan2.2 T2V/I2V) are held in the test archive and will be published on the 388 device page after methodology review; they are not promoted here.

## Reading order

1. [Benchmark report](./benchmarks/minimax-h3-2step-395.md) — setup, measurements, before/after, cross-device boundary
2. [Deployment guide](./benchmarks/deployment-guide.md) — reproducible environment build
3. [Methodology](../methodology.md) — comparison rules shared with the LLM reports
