# Qwen3.8-Flash-Next with llama.cpp — A9 Mega 388

Recorded on physical GEEKOM A9 Mega 388 hardware. This page contains **10 measurements**.

[Device and system configuration](../README.md#1-device-and-hardware-configuration) · [Measurement definitions](../../methodology.md) · [CSV snapshot](../test-records.csv)

These are the earlier llama.cpp configurations. For the current single-device Strata results, see the [Strata benchmark](./qwen3.8-flash-next-strata.md).

## Dual-node cascade

Model: `Dual-node cascade Qwen3.8-Flash-Next-UD-Q4_K_XL.gguf (111.4GB) mtp-Qwen3.8-Flash-Next-Q4_K_M.gguf (2.8GB)`.

- Acceleration: `Yes(MTP) N=2`
- Records: 5

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 7954 | 0.67 | 191.97 | 30.76 | 259.25 | 62.4/57.5 |
| 8K | 4160 | 27.36 | 299.42 | 26.14 | 186.5 | 63.8/57.7 |
| 16K | 11079 | 55.33 | 296.09 | 25.62 | 487.77 | 63.7/57.8 |
| 32K | 2316 | 129.85 | 252.36 | 23.68 | 227.65 | 64.7/57.8 |
| 128K | 4452 | 858.93 | 152.6 | 10.62 | 1278.13 | 65.7/58.05 |

<details>
<summary>Test commands</summary>

```bash
Worker: LD_LIBRARY_PATH="$PWD:$PWD/lib:$PWD/bin:$LD_LIBRARY_PATH" && ./ggml-rpc-server -H 192.168.10.10 -p 50052 -t 16
Host: ./llama-server -m /home/user/Qwen3.8-Flash-Next-UD-Q4_K_XL/Qwen3.8-Flash-Next-UD-Q4_K_XL-00001-of-00004.gguf -ngl 99 -c 256000 -b 2048 -ub 1024 -fa on -np 1 --rpc 192.168.10.10:50052 --host 127.0.0.1 --port 8080 --metrics -lv 4 -md /home/user/Qwen3.8-Flash-Next-UD-Q4_K_XL/mtp-Qwen3.8-Flash-Next-Q4_K_M.gguf -ngld 99 --spec-type draft-mtp --spec-draft-n-max 2
```

</details>

### Inference engine

- Framework: `llama.cpp`
- Build: `b10830-mix-d5c17a0`
- Source: https://github.com/unslothai/llama.cpp/releases/tag/b10830-mix-d5c17a0

## Triple-node cascade

Model: `Triple-node cascade Qwen3.8-Flash-Next-UD-Q4_K_XL.gguf (111.4GB) mtp-Qwen3.8-Flash-Next-Q4_K_M.gguf (2.8GB)`.

- Acceleration: `Yes(MTP) N=2`
- Records: 5

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 5774 | 0.68 | 187.52 | 28 | 206.9 | 56.5/50.8/49.4 |
| 8K | 3790 | 27.57 | 297.14 | 26.9 | 168.46 | 58.3/51.1/49.6 |
| 16K | 3581 | 59.16 | 276.94 | 23.94 | 208.74 | 59.5/51.2/49.5 |
| 32K | 6925 | 136.32 | 240.37 | 22.85 | 439.39 | 60.1/51.6/49.56 |
| 128K | 2354 | 910.03 | 144.03 | 12.28 | 1101.73 | 64.6/51.7/49.97 |

<details>
<summary>Test commands</summary>

```bash
Worker 1: LD_LIBRARY_PATH="$PWD:$PWD/lib:$PWD/bin:$LD_LIBRARY_PATH" && ./ggml-rpc-server -H 192.168.10.10 -p 50052 -t 16
Worker 2: LD_LIBRARY_PATH="$PWD:$PWD/lib:$PWD/bin:$LD_LIBRARY_PATH" && ./ggml-rpc-server -H 192.168.10.30 -p 50053 -t 16
Host: ./llama-server -m /home/user/Qwen3.8-Flash-Next-UD-Q4_K_XL/Qwen3.8-Flash-Next-UD-Q4_K_XL-00001-of-00004.gguf -ngl 99 -c 256000 -b 4096 -ub 2048 -fa on -np 1 --rpc 192.168.10.10:50052,192.168.10.30:50053 --host 127.0.0.1 --port 8080 --metrics -lv 4 -md /home/user/Qwen3.8-Flash-Next-UD-Q4_K_XL/mtp-Qwen3.8-Flash-Next-Q4_K_M.gguf -ngld 99 --spec-type draft-mtp --spec-draft-n-max 2
```

</details>

### Inference engine

- Framework: `llama.cpp`
- Build: `b10830-mix-d5c17a0`
- Source: https://github.com/unslothai/llama.cpp/releases/tag/b10830-mix-d5c17a0
