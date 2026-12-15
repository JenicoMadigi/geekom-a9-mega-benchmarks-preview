# Qwen3.8-Flash-Next with Strata on the A9 Mega 388

The GEEKOM A9 Mega 388 hits a practical sweet spot for running large Qwen mixture-of-experts (MoE) models locally. It pairs an **AMD Ryzen AI Max+ 388 and 64 GB of unified LPDDR5X memory** with **Strata's SSD offload**, which lets the engine load SSD-backed expert weights as needed. [GEEKOM A9 Mega specifications](https://www.geekompc.com/geekom-a9-mega-ai-mini-pc/)

With multi-token prediction (MTP N=4), Strata 0.2.2 ran both **UD-Q4_K_XL (111.4 GB)** and **GSQ-RCO-IQ3_S (83.6 GB)** on one 64 GB device with SSD-backed weights. Q4_K_XL generated **17.0–20.2 tokens/s** and IQ3_S generated **24.7–31.3 tokens/s** across seven prompt lengths, from 128 tokens to 128K.

## Test setup

| Item | Recorded configuration |
| --- | --- |
| Device | One GEEKOM A9 Mega 388 with 64 GB unified LPDDR5X memory |
| Processor and graphics | AMD Ryzen AI Max+ 388 with Radeon 8060S. [AMD specifications](https://www.amd.com/en/products/processors/laptop/ryzen/ai-300-series/amd-ryzen-ai-max-plus-388.html) |
| Software | Ubuntu 26.04, ROCm 10.0.0, Strata 0.2.2 |
| Model weights | SSD-backed UD-Q4_K_XL (111.4 GB) and GSQ-RCO-IQ3_S (83.6 GB) |
| Acceleration settings | MTP N=4 and a baseline with MTP and suffix drafting both off |
| Context | `--max-context 256000` with an INT8 KV cache. Measurements cover 128 through 128K input tokens. |

Each acceleration setting has one recorded run per input length, for 28 measurements across the two models in total. [Strata project](https://github.com/Niko1221/Strata)

## Q4_K_XL results on the 64 GB 388

| Input tokens | Decode, MTP N=4 (tok/s) | Decode, baseline (tok/s) | Prefill, MTP N=4 (tok/s) | TTFT, MTP N=4 (s) |
| --- | ---: | ---: | ---: | ---: |
| 128 | 18.9 | 15.7 | 39 | 3.33 |
| 4K | 17 | 14.9 | 366 | 11.25 |
| 8K | 19.5 | 17.2 | 370 | 22.19 |
| 16K | 19.7 | 17.3 | 421 | 38.97 |
| 32K | 18.1 | 17.3 | 441 | 74.36 |
| 64K | 20.2 | 16.7 | 454 | 144.4 |
| 128K | 19.9 | 15.5 | 423 | 309.91 |

The baseline disables both MTP and suffix drafting. This configuration runs the 111.4 GB model on one 64 GB device using SSD offload.

## IQ3_S results on the 64 GB 388

Decode measures generation speed, prefill measures prompt processing speed, and time to first token (TTFT) measures the wait from sending the request to receiving the first token. The baseline disables both MTP and suffix drafting.

| Input tokens | Decode, MTP N=4 (tok/s) | Decode, baseline (tok/s) | Prefill, MTP N=4 (tok/s) | TTFT, MTP N=4 (s) |
| --- | ---: | ---: | ---: | ---: |
| 128 | 31.3 | 23.6 | 77 | 1.69 |
| 4K | 28.4 | 22.4 | 516 | 7.97 |
| 8K | 28.4 | 23.4 | 524 | 15.67 |
| 16K | 30.0 | 24.1 | 611 | 26.85 |
| 32K | 30.6 | 23.8 | 648 | 50.60 |
| 64K | 24.7 | 23.2 | 644 | 101.80 |
| 128K | 24.9 | 22.5 | 629 | 208.42 |

At 128K, the MTP N=4 configuration decoded about **11% faster** than the baseline. With MTP N=4, generation stayed near 25 tokens/s at 64K and 128K, while the first-token wait grew from about **1 minute 42 seconds** to **3 minutes 28 seconds**.

## Historical comparison with the earlier 395 llama.cpp run

The 64 GB 388 uses **Strata 0.2.2, GSQ-RCO-IQ3_S (83.6 GB), and MTP N=4**. The earlier 128 GB 395 run uses **`llama.cpp` (`b10909-mix-bea84f7`), UD-Q4_K_XL (111.4 GB), and MTP N=2**. The newer [395 Strata results](../../A9-Mega-395/benchmarks/qwen3.8-flash-next-strata.md) are documented separately. This historical comparison covers all six input lengths measured on both single-device configurations. [A9 Mega 395 benchmark and launch command](../../A9-Mega-395/benchmarks/qwen3.8-flash-next-llama-cpp.md#single-device)

| Input tokens | 388 decode (tok/s) | 395 decode (tok/s) | 388 TTFT (s) | 395 TTFT (s) |
| --- | ---: | ---: | ---: | ---: |
| 128 | 31.3 | 32.43 | 1.69 | 0.97 |
| 8K | 28.4 | 28.48 | 15.67 | 26.96 |
| 16K | 30.0 | 25.88 | 26.85 | 58.33 |
| 32K | 30.6 | 23.58 | 50.60 | 112.14 |
| 64K | 24.7 | 18.06 | 101.80 | 283.41 |
| 128K | 24.9 | 15.45 | 208.42 | 720.61 |

The 395 led on both metrics at 128 input tokens. At 8K, decode was nearly tied and the 388 returned the first token sooner. From 16K to 128K, the 388 led on both metrics at every shared input length. At 128K, it decoded **61% faster** and cut first-token wait by **71%** while using a machine with half the installed memory.

Hardware, quantization, engine, and MTP settings all vary between the two configurations. The measurements show how the complete setups performed. A separate evaluation would be needed to compare output quality.

## Full measurements and reproduction

[Device and system configuration](../README.md#1-device-and-hardware-configuration) · [Measurement definitions](../../methodology.md) · [388 CSV snapshot](../test-records.csv)

### Q4_K_XL, MTP N=4

- Acceleration: `Yes(MTP) N=4`
- Records: 7

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM / memory (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 501 | 3.33 | 39 | 18.9 | 29.79 | 52.63 (+11.06) |
| 4K | 710 | 11.25 | 366 | 17 | 52.96 | 52.23 (+11.26) |
| 8K | 633 | 22.19 | 370 | 19.5 | 54.6 | 52.35 (+11.86) |
| 16K | 901 | 38.97 | 421 | 19.7 | 84.65 | 51.91 (+11.60) |
| 32K | 602 | 74.36 | 441 | 18.1 | 107.56 | 52.00 (+11.42) |
| 64K | 900 | 144.4 | 454 | 20.2 | 189.1 | 52.30 (+11.61) |
| 128K | 2874 | 309.91 | 423 | 19.9 | 454.28 | 51.95 (+11.85) |

<details>
<summary>Test commands</summary>

```bash
.venv/bin/python -m serve.server --engine strata --port 8082 --config /dev/stdin <<'EOF'
{"exe":"engine/strata","args":["--pack","/home/u2604/Strata-data/packs/unsloth-ud-q4_k_xl","--native","/home/u2604/model/Qwen3.8-Flash-Next-UD-Q4_K_XL/Qwen3.8-Flash-Next-UD-Q4_K_XL-00001-of-00004.gguf","--expert-profile","data/expert-profile.bin","--expert-cache","auto","--prefill","auto","--spec","4","--spec-min-p","0.5","--mtp","/home/u2604/Strata-data/mtp/rt","--resident-budget-gib", "71","--max-context","256000","--kv","int8","--vision","--vram-reserve-mib","700"],"cwd":".","tokenizer":"/home/u2604/Strata-data/packs/unsloth-ud-q4_k_xl/tokenizer","model_name":"qwen3.8-flash-next-unsloth-ud-q4_k_xl","log":"strata-unsloth-ud-q4_k_xl.log","host":"127.0.0.1","lib_dirs":["/home/u2604/Strata-0.2.2/.venv/lib/python3.14/site-packages/_rocm_sdk_devel/lib","/home/u2604/Strata-0.2.2/.venv/lib/python3.14/site-packages/_rocm_sdk_libraries_gfx1151/lib"],"env":{"STRATA_HIPBLASLT_TUNING":"/home/u2604/Strata-0.2.2/tools/hip/gfx1151-hipblaslt-100400.txt"},"vision":{"exe":"engine/strata-vision-hip","mmproj":"/home/u2604/Strata-data/models/mmproj-Qwen3.8-Flash-Next-BF16.gguf","model":"/home/u2604/model/Qwen3.8-Flash-Next-UD-Q4_K_XL/Qwen3.8-Flash-Next-UD-Q4_K_XL-00001-of-00004.gguf","gpu":true,"max_tokens":1024,"cpu_exe":"engine/strata-vision"}}
EOF
```

</details>

### Q4_K_XL, MTP and suffix off

- Acceleration: `No (MTP and suffix off)`
- Records: 7

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM / memory (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 249 | 3.19 | 41 | 15.7 | 18.98 | 51.54 (+10.47) |
| 4K | 631 | 11.26 | 366 | 14.9 | 53.54 | 51.54 (+10.48) |
| 8K | 626 | 20.75 | 396 | 17.2 | 57.08 | 51.64 (+11.85) |
| 16K | 676 | 38.52 | 426 | 17.3 | 77.54 | 51.37 (+11.70) |
| 32K | 1255 | 75.39 | 435 | 17.3 | 147.87 | 52.48 (+11.13) |
| 64K | 425 | 144.41 | 454 | 16.7 | 169.8 | 52.46 (+11.44) |
| 128K | 602 | 307.75 | 426 | 15.5 | 346.52 | 52.41 (+11.15) |

<details>
<summary>Test commands</summary>

```bash
.venv/bin/python -m serve.server --engine strata --port 8082 --config /dev/stdin <<'EOF'
{"exe":"engine/strata","args":["--pack","/home/u2604/Strata-data/packs/unsloth-ud-q4_k_xl","--native","/home/u2604/model/Qwen3.8-Flash-Next-UD-Q4_K_XL/Qwen3.8-Flash-Next-UD-Q4_K_XL-00001-of-00004.gguf","--expert-profile","data/expert-profile.bin","--expert-cache","auto","--prefill","auto","--spec","4","--spec-min-p","0.5","--suffix-draft","0","--resident-budget-gib", "71","--max-context","256000","--kv","int8","--vision","--vram-reserve-mib","700"],"cwd":".","tokenizer":"/home/u2604/Strata-data/packs/unsloth-ud-q4_k_xl/tokenizer","model_name":"qwen3.8-flash-next-unsloth-ud-q4_k_xl","log":"strata-unsloth-ud-q4_k_xl.log","host":"127.0.0.1","lib_dirs":["/home/u2604/Strata-0.2.2/.venv/lib/python3.14/site-packages/_rocm_sdk_devel/lib","/home/u2604/Strata-0.2.2/.venv/lib/python3.14/site-packages/_rocm_sdk_libraries_gfx1151/lib"],"env":{"STRATA_HIPBLASLT_TUNING":"/home/u2604/Strata-0.2.2/tools/hip/gfx1151-hipblaslt-100400.txt"},"vision":{"exe":"engine/strata-vision-hip","mmproj":"/home/u2604/Strata-data/models/mmproj-Qwen3.8-Flash-Next-BF16.gguf","model":"/home/u2604/model/Qwen3.8-Flash-Next-UD-Q4_K_XL/Qwen3.8-Flash-Next-UD-Q4_K_XL-00001-of-00004.gguf","gpu":true,"max_tokens":1024,"cpu_exe":"engine/strata-vision"}}
EOF
```

</details>

### IQ3_S, MTP N=4

- Acceleration: `Yes(MTP) N=4`
- Records: 7

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM / memory (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 615 | 1.69 | 77 | 31.3 | 21.31 | 52.92 (+5.03) |
| 4K | 780 | 7.97 | 516 | 28.4 | 35.4 | 52.93 (+5.04) |
| 8K | 680 | 15.67 | 524 | 28.4 | 39.58 | 52.57 (+4.87) |
| 16K | 990 | 26.85 | 611 | 30 | 59.82 | 52.96 (+4.92) |
| 32K | 1673 | 50.6 | 648 | 30.6 | 105.24 | 52.18 (+4.92) |
| 64K | 644 | 101.8 | 644 | 24.7 | 127.84 | 53.12 (+5.16) |
| 128K | 551 | 208.42 | 629 | 24.9 | 230.51 | 53.10 (+4.61) |

<details>
<summary>Test commands</summary>

```bash
.venv/bin/python -m serve.server --engine strata --port 8082 --config /dev/stdin <<'EOF'
{"exe":"engine/strata","args":["--pack","/home/u2604/Strata-data/packs/iq3_s","--native","/home/u2604/model/iq3/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf","--ple-gguf","/home/u2604/model/iq3/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00002-of-00002.gguf","--mmap-experts","--expert-profile","data/expert-profile.bin","--expert-cache","auto","--prefill","auto","--spec","4","--spec-min-p","0.5","--mtp","/home/u2604/Strata-data/mtp/rt","--max-context","256000","--kv","int8","--vision","--vram-reserve-mib","700"],"cwd":".","tokenizer":"/home/u2604/Strata-data/packs/iq3_s/tokenizer","model_name":"qwen3.8-flash-next-iq3_s","log":"strata-iq3_s.log","host":"127.0.0.1","lib_dirs":["/home/u2604/Strata-0.2.2/.venv/lib/python3.14/site-packages/_rocm_sdk_devel/lib","/home/u2604/Strata-0.2.2/.venv/lib/python3.14/site-packages/_rocm_sdk_libraries_gfx1151/lib"],"env":{"STRATA_HIPBLASLT_TUNING":"/home/u2604/Strata-0.2.2/tools/hip/gfx1151-hipblaslt-100400.txt"},"vision":{"exe":"engine/strata-vision-hip","mmproj":"/home/u2604/Strata-data/models/mmproj-Qwen3.8-Flash-Next-BF16.gguf","model":"/home/u2604/model/iq3/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf","gpu":true,"max_tokens":1024,"cpu_exe":"engine/strata-vision"}}
EOF
```

</details>

### IQ3_S, MTP and suffix off

- Acceleration: `No (MTP and suffix off)`
- Records: 7

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM / memory (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 328 | 1.7 | 77 | 23.6 | 15.56 | 52.73 (+4.76) |
| 4K | 762 | 8.54 | 482 | 22.4 | 42.52 | 52.88 (+5.04) |
| 8K | 550 | 14.96 | 549 | 23.4 | 38.43 | 52.26 (+5.15) |
| 16K | 560 | 26.34 | 623 | 24.1 | 49.54 | 52.24 (+5.17) |
| 32K | 654 | 50.15 | 654 | 23.8 | 77.58 | 52.04 (+4.81) |
| 64K | 511 | 100.87 | 650 | 23.2 | 122.85 | 52.13 (+5.55) |
| 128K | 549 | 214.21 | 612 | 22.5 | 238.57 | 52.41 (+4.72) |

<details>
<summary>Test commands</summary>

```bash
.venv/bin/python -m serve.server --engine strata --port 8082 --config /dev/stdin <<'EOF'
{"exe":"engine/strata","args":["--pack","/home/u2604/Strata-data/packs/iq3_s","--native","/home/u2604/model/iq3/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf","--ple-gguf","/home/u2604/model/iq3/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00002-of-00002.gguf","--mmap-experts","--expert-profile","data/expert-profile.bin","--expert-cache","auto","--prefill","auto","--spec","4","--spec-min-p","0.5","--suffix-draft","0","--max-context","256000","--kv","int8","--vision","--vram-reserve-mib","700"],"cwd":".","tokenizer":"/home/u2604/Strata-data/packs/iq3_s/tokenizer","model_name":"qwen3.8-flash-next-iq3_s","log":"strata-iq3_s.log","host":"127.0.0.1","lib_dirs":["/home/u2604/Strata-0.2.2/.venv/lib/python3.14/site-packages/_rocm_sdk_devel/lib","/home/u2604/Strata-0.2.2/.venv/lib/python3.14/site-packages/_rocm_sdk_libraries_gfx1151/lib"],"env":{"STRATA_HIPBLASLT_TUNING":"/home/u2604/Strata-0.2.2/tools/hip/gfx1151-hipblaslt-100400.txt"},"vision":{"exe":"engine/strata-vision-hip","mmproj":"/home/u2604/Strata-data/models/mmproj-Qwen3.8-Flash-Next-BF16.gguf","model":"/home/u2604/model/iq3/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-00001-of-00002.gguf","gpu":true,"max_tokens":1024,"cpu_exe":"engine/strata-vision"}}
EOF
```

</details>

## Related records

- [A9 Mega 395 Strata benchmark](../../A9-Mega-395/benchmarks/qwen3.8-flash-next-strata.md)
- [Earlier 388 llama.cpp deployments](./qwen3.8-flash-next-llama-cpp.md#dual-node-cascade)
