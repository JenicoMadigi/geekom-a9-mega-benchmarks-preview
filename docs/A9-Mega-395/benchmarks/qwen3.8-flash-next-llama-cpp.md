# Qwen3.8-Flash-Next with llama.cpp — A9 Mega 395

Recorded on physical GEEKOM A9 Mega 395 hardware. This page contains **12 measurements**.

[Device and system configuration](../README.md#1-device-and-hardware-configuration) · [Measurement definitions](../../methodology.md) · [CSV snapshot](../test-records.csv)

These are the earlier llama.cpp configurations. For the current single-device Strata results, see the [Strata benchmark](./qwen3.8-flash-next-strata.md).

## Single device

Model: `Qwen3.8-Flash-Next-UD-Q4_K_XL.gguf (111.4GB) mtp-Qwen3.8-Flash-Next-Q4_K_M.gguf (2.8GB)`.

- Deployment: single device
- Acceleration: `Yes(MTP) N=2`
- Records: 6

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 5000 | 0.97 | 132.22 | 32.43 | 155.15 | 101.61 (+30.17) |
| 8K | 1604 | 26.96 | 303.83 | 28.48 | 83.28 | 101.71 (+30.87) |
| 16K | 2617 | 58.33 | 280.89 | 25.88 | 159.45 | 101.84 (+31.89) |
| 32K | 2695 | 112.14 | 292.21 | 23.58 | 226.43 | 101.80 (+30.96) |
| 64K | 1965 | 283.41 | 231.24 | 18.06 | 392.22 | 102.14 (+31.54) |
| 128K | 5000 | 720.61 | 181.89 | 15.45 | 1044.24 | 102.50 (+32.56) |

<details>
<summary>Test commands</summary>

```bash
./llama-server -m /home/user/mode/Qwen3.8-Flash-Next-UD-Q4_K_XL/Qwen3.8-Flash-Next-UD-Q4_K_XL-00001-of-00004.gguf -ngl 99 -c 256000 -b 4096 -ub 2048 -fa on -np 1 --host 127.0.0.1 --port 8080 --metrics -lv 4 -md /home/user/mode/Qwen3.8-Flash-Next-UD-Q4_K_XL/mtp-Qwen3.8-Flash-Next-Q4_K_M.gguf -ngld 99 --spec-type draft-mtp --spec-draft-n-max 2
```

</details>

### Inference engine

- Framework: `llama.cpp`
- Build: `b10909-mix-bea84f7`
- Source: https://github.com/unslothai/llama.cpp/releases/tag/b10909-mix-bea84f7

## Dual-node cascade

Model: `Dual-node cascade Qwen3.8-Flash-Next-UD-Q4_K_XL.gguf (111.4GB) mtp-Qwen3.8-Flash-Next-Q4_K_M.gguf (2.8GB)`.

- Acceleration: `Yes(MTP) N=2`
- Records: 6

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 2876 | 0.84 | 151.58 | 34.27 | 84.77 | 101.41/64.86 |
| 8K | 618 | 19.86 | 412.4 | 30.66 | 40.02 | 102.47/64.95 |
| 16K | 5000 | 41.1 | 398.65 | 27.78 | 221.08 | 103.06/64.97 |
| 32K | 971 | 90.73 | 361.15 | 27.9 | 125.54 | 103.70/64.88 |
| 128K | 2150 | 566.14 | 231.52 | 15.16 | 707.96 | 107.35/64.77 |
| 256K | 5000 | 1619.07 | 161.91 | 10.5 | 2095.26 | 114.83/64.95 |

<details>
<summary>Test commands</summary>

```bash
Worker start command: ./ggml-rpc-server -H 10.10.10.2 -p 50052 -t 16
Host start command: /home/user/app-b10909-mix-bea84f7-linux-x64-rocm-gfx1151.tar./llama-server -m /home/user/mode/Qwen3.8-Flash-Next-UD-Q4_K_XL/Qwen3.8-Flash-Next-UD-Q4_K_XL-00001-of-00004.gguf -ngl 99 -c 256000 -b 4096 -ub 2048 -fa on -np 1 --rpc 10.10.10.2:50052 --host 127.0.0.1 --port 8080 --metrics -lv 4 -md /home/user/mode/Qwen3.8-Flash-Next-UD-Q4_K_XL/mtp-Qwen3.8-Flash-Next-Q4_K_M.gguf -ngld 99 --spec-type draft-mtp --spec-draft-n-max 2
```

</details>

### Inference engine

- Framework: `llama.cpp`
- Build: `b10909-mix-bea84f7`
- Source: https://github.com/unslothai/llama.cpp/releases/tag/b10909-mix-bea84f7

## Memory and coverage notes

The two-part memory readings report GPU VRAM plus CPU RAM holding N-gram embedding data. The CPU portion can use virtual memory, so the combined readings can exceed 128 GB. The single-device run has no 256K measurement; the dual-node run has no 64K measurement.

The recorded dual-node host command contains an unusual executable path ending in `.tar./llama-server`; verify the executable path in your environment before reproducing it.
