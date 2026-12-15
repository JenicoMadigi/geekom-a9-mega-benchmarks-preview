# Qwen3.6-35B-A3B with llama.cpp — A9 Mega 388

Recorded on physical GEEKOM A9 Mega 388 hardware. This page contains **7 measurements**.

[Device and system configuration](../README.md#1-device-and-hardware-configuration) · [Measurement definitions](../../methodology.md) · [CSV snapshot](../test-records.csv)

## Single device

Model: `Qwen3.6-35B-A3B-UD-Q4_K_M-GGUF (22.7GB) llama-b11065`.

- Acceleration: `Yes(MTP) N=2`
- Records: 7

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 3094 | 0.16 | 822.22 | 68.03 | 45.64 | 33.31 |
| 8K | 3000 | 6.61 | 1239.7 | 67.76 | 50.88 | 33.35 |
| 16K | 2039 | 14.79 | 1107.6 | 63.55 | 46.88 | 33.42 |
| 32K | 2408 | 32.51 | 1007.86 | 54.3 | 76.86 | 33.46 |
| 64K | 2832 | 103.58 | 632.7 | 50.3 | 159.88 | 33.57 |
| 128K | 1023 | 218.14 | 600.87 | 32.61 | 249.51 | 33.81 |
| 256K | 1575 | 645.04 | 406.4 | 21.66 | 717.75 | 34.28 |

<details>
<summary>Test commands</summary>

```bash
./llama-server -m /home/user/Qwen3.6-35B-A3B-UD-Q4_K_M.gguf -ngl 99 --spec-type draft-mtp --spec-draft-n-max 2 -c 256000 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --host 127.0.0.1 --port 8080
```

</details>

### Inference engine

- Framework: `llama.cpp`
- Build: `b11065`
- Source: https://github.com/ggml-org/llama.cpp/releases?page=31#release-b11065
