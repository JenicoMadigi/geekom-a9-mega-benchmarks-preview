# MiniMax H3 with 2-step DWD on the A9 Mega 395: measured video generation

This report records text-to-video measurements on the **GEEKOM A9 Mega 395 (128 GB unified memory)** using ComfyUI, the ComfyUI-piFlow plugin, and the MiniMax H3 `FL2VA` model set with a **2-step DWD adapter**. It is a separate workload from the LLM benchmarks in this repository: LLM reports live under `docs/A9-Mega-395/` and `docs/A9-Mega-388/`, and this page does not modify them.

**Headline result.** On the same device and model set, the 2-step DWD pipeline finishes a 5 s / 124-frame clip in **49.59 s** (**4.58×** the recorded 4-step run) and a 15 s / 362-frame clip in **136.15 s** (**8.64×** the recorded 4-step run), under the controlled comparison in [Section 3](#3-controlled-beforeafter-4-step-versus-2-step-dwd).

## 1. Test setup and coverage

| Item | Recorded configuration |
| --- | --- |
| Device | One GEEKOM A9 Mega 395; AMD Ryzen AI MAX+ 395; Radeon 8060S; 128 GB LPDDR5X unified memory |
| System | Ubuntu 26.04.1 LTS; ROCm 10.0; PyTorch 2.14.1+rocm7.2 |
| Framework | ComfyUI 0.47.0 (requires ≥ 0.45); ComfyUI-piFlow v1.4.2 (11 registered nodes) |
| Main model | `minimax_h3_fl2va_pruned_int8_convrot.safetensors` (19.53 GiB, audio-video joint generation) |
| Adapter | `pi_h3_2step_dwd_adapter_int8_convrot.safetensors` (2.04 GiB); `pi_h3_1_5_2step` variant used for the 1312×736 tier |
| Text encoder | `qwen3vl_32b_minimax_h3_int8_convrot.safetensors` (~25 GB, Qwen3-VL 32B) |
| VAE | `minimax_h3_video_vae_int8_convrot.safetensors` (2.62 GiB; decode skipped by DWD); `minimax_h3_audio_vae_fp32.safetensors` (0.56 GiB) |
| Frame rate | 24 fps; clip tiers 5 s (124 frames), 10 s (243), 15 s (362), 20 s (481) |
| Coverage | 8 controlled measurements (two resolutions × four durations), plus 4 repeated samples at 1312×736 |

Generation time below is end-to-end wall-clock for the diffusion + decode pass on one device; model load time is excluded. Per-frame cost = total generation time ÷ recorded frame count.

## 2. Measured 2-step DWD performance

### 2.1 640×480 and 768×1024, 24 fps

| Resolution | Clip duration | Frames | Generation time (s) | Time per frame (s) |
| --- | --- | ---: | ---: | ---: |
| 640×480 | 5.167 s | 124 | 49.59 | 0.400 |
| 640×480 | 10.125 s | 243 | 86.67 | 0.357 |
| 640×480 | 15.083 s | 362 | 136.15 | 0.376 |
| 640×480 | 20.042 s | 481 | 196.31 | 0.408 |
| 768×1024 | 5.167 s | 124 | 135.90 | 1.096 |
| 768×1024 | 10.125 s | 243 | 261.52 | 1.076 |
| 768×1024 | 15.083 s | 362 | 465.89 | 1.287 |
| 768×1024 | 20.042 s | 481 | 796.89 | 1.657 |

![A9 Mega 395 H3 generation time by resolution and clip duration](../../images/h3-395-generation-time.svg)

At 640×480 the per-frame cost stays in a narrow 0.357–0.408 s band from 5 s to 20 s, so total time scales nearly linearly with clip length. At 768×1024 the per-frame cost rises from 1.076 s to 1.657 s as the clip grows, so longer clips carry a per-frame penalty.

### 2.2 1312×736 tier, `pi_h3_1_5_2step` adapter

| Resolution | Clip duration | Frames | Generation time (s) | Samples (s) |
| --- | --- | ---: | ---: | --- |
| 1312×736 | 5.167 s | 124 | 200.0 (mean of 3) | 230 / 195 / 175 |
| 1312×736 | 15.083 s | 362 | 867.0 | single run |
| 1312×736 | 20.042 s | 481 | 1,685.75 (mean of 4) | 1341 / 1769 / 1754 / 1879 |

No 10 s measurement was recorded at this tier. Repeated samples vary by ±15% around the mean; treat the means as indicative, not guaranteed.

## 3. Controlled before/after: 4-step versus 2-step DWD

The comparison uses the same device, main model, and frame count; only the sampling pipeline differs. The 4-step records come from the earlier conventional-pipeline test sheet at 864×480; the 2-step DWD records come from Section 2 at 640×480. Both are 480p-class resolutions (width differs by about 26%), so the ratio is an approximate same-resolution comparison, not an exact equal-pixel measurement.

| Clip | Pipeline | Resolution | Frames | Generation time (s) | Time per frame (s) | Ratio |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 5 s | 4-step conventional | 864×480 | 124 | 226.91 | 1.830 | — |
| 5 s | 2-step DWD | 640×480 | 124 | 49.59 | 0.400 | **4.58× faster** |
| 15 s | 4-step conventional | 864×480 | 362 | 1,176.84 | 3.251 | — |
| 15 s | 2-step DWD | 640×480 | 362 | 136.15 | 0.376 | **8.64× faster** |

![2-step DWD versus 4-step conventional generation time](../../images/h3-2step-vs-4step.svg)

The ratio grows with clip length because the 4-step per-frame cost climbs from 1.830 s to 3.251 s, while the 2-step DWD per-frame cost stays flat (0.400 s to 0.376 s). These figures compare complete recorded pipelines; they do not isolate a single component's contribution.

## 4. Why 2-step DWD is faster

![Conventional pipeline versus 2-step DWD pipeline](../../images/pipeline-2step-dwd.svg)

1. **Sampling compressed to two steps.** The piFlow adapter patches the main model so the denoising schedule runs two steps instead of the conventional multi-step schedule.
2. **DWD head decodes RGB pixels at the last step.** The video VAE decode pass is skipped; the DWD head emits RGB frames directly, which removes a full-frame decode pass and a round-trip through latent space.
3. **Audio keeps the audio VAE.** Sound still goes through `minimax_h3_audio_vae_fp32`; only the video VAE decode is bypassed.
4. **AMD route adaptations required for stability** (see the deployment guide): text encoder NVFP4 → int8_convrot; SolAttn → built-in BlockSparseAttention; both adapter slots filled with the 2-step variant; main model and adapter revisions must match.

## 5. Cross-device capability: where memory sets the boundary

The table below records MiniMax H3 generation minutes from the comparison test sheet under the **conventional pipeline**, alongside recorded memory footprints. Blank cells mean the device could not complete the job in that sheet.

| Tier | Jetson T5000 | RTX 4090 (24 GB) | RTX 5090 (32 GB) | A9 Mega 395 (128 GB) | Memory note |
| --- | ---: | ---: | ---: | ---: | --- |
| 480P 5 s | 2.3 | 1.7 | 1.3 | 3.5 | ~20 GB, no offload |
| 480P 10 s | 4.9 | 3.3 | 2.5 | 7.5 | ~20 GB, no offload |
| 480P 15 s | 7.8 | 5.3 | 3.1 | 12.3 | ~20 GB, no offload |
| 720P 5 s | 5.4 | 4.0 | 3.0 | 8.6 | ~24 GB, no offload |
| 720P 10 s | 12.5 | 8.5 | 6.5 | 19.5 | ~44 GB, offload |
| 720P 15 s | 21.5 | — | 8.6 | 33.3 | ~75 GB; 4090 cannot complete |
| 1080P 5 s | 14.4 | — | — | 22.7 | ~75 GB, offload unavailable |
| 1080P 10 s | 37.0 | — | — | 59.2 | ~77 GB, offload unavailable |
| 1080P 15 s | 67.9 | — | — | 114.0 | ~78 GB, offload unavailable |

![1080p 15 s capability comparison across devices](../../images/cross-device-1080p-h3.svg)

Read this table as a **capability boundary**, not a speed ranking. On short 480P clips the desktop GPUs finish faster; the boundary appears at 720P 15 s and 1080P, where the working set exceeds 24–32 GB VRAM and offload is not available. Only the T5000 (128 GB) and the A9 Mega 395 (128 GB unified) completed the 1080P tiers in this sheet. The 395 row here uses the conventional pipeline; the Section 2 2-step DWD numbers are a different, faster configuration on the same device and must not be divided against this table's 395 row to claim a cross-device ratio.

### 5.1 Power and positioning

| Device | Typical power | Memory | 1080P 15 s | Positioning note |
| --- | --- | --- | --- | --- |
| Jetson T5000 | 40–130 W, quiet | 128 GB unified | Completed, 67.9 min | Industrial edge; module USD 4,499; complete system ~¥40,800 |
| RTX 4090 desktop | 450 W | 24 GB | Cannot complete | Fast short clips; GPU USD 1,599; complete system ¥3–4万 |
| RTX 5090 desktop | 575 W | 32 GB | Cannot complete | Fastest short clips; GPU USD 1,999; complete system ¥6–7.5万 |
| A9 Mega 395 | 45–120 W | 128 GB unified | Completed, 114 min | Self-assembled in this test; overseas system reference USD 1,999–3,800; domestic ¥15,000+ |

![Unified memory versus discrete VRAM architecture](../../images/unified-memory-architecture.svg)

## 6. Scope and data limits

- Each tier has one recorded measurement except the repeated 1312×736 samples. Repeated-run variability, ambient temperature, and power-profile settings were not recorded.
- Output quality (fidelity, motion consistency, audio sync) was not evaluated here; speed does not establish quality equivalence.
- The cross-device table comes from the conventional-pipeline comparison sheet; desktop GPU figures are approximate per that sheet, and prices are 2026-10 market references, not quotes.
- The 2-step DWD section measures ComfyUI + piFlow v1.4.2 on the 395 only; results on the 388 or other ROCm devices are not recorded here.
- Sample output clips are retained with the test archive; attach them alongside this report before publication when available.

## 7. Related pages

- [Deployment guide: ROCm → Python → ComfyUI → models → service](./deployment-guide.md)
- [Video-generation module index](./README.md)
- [LLM benchmarks on this device](../A9-Mega-395/README.md) — unchanged by this module
- [Methodology](../methodology.md) — comparison rules shared with the LLM reports
