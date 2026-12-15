# Qwen3.8-27B FP4-FAST with q38rocm — A9 Mega 395

Recorded on physical GEEKOM A9 Mega 395 hardware. This page contains **7 measurements**.

[Device and system configuration](../README.md#1-device-and-hardware-configuration) · [Measurement definitions](../../methodology.md) · [CSV snapshot](../test-records.csv)

## Single device

Model: `Qwen3.8-27B-FP4-FAST-GGUF`.

- Acceleration: `Yes(MTP) N=4`
- Records: 7

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 3000 | 0.4 | 318.64 | 31.29 | 96.28 | 26.8 |
| 8K | 2087 | 23.56 | 347.73 | 25.43 | 105.63 | 26.8 |
| 16K | 3000 | 51.11 | 320.57 | 24.51 | 173.51 | 26.9 |
| 32K | 3000 | 118.52 | 276.48 | 20.28 | 266.45 | 26.8 |
| 64K | 3000 | 306.21 | 214.02 | 15.42 | 500.77 | 26.7 |
| 128K | 3000 | 865.62 | 151.42 | 8.95 | 1200.81 | 26.7 |
| 256K | 392 | 2775.48 | 94.45 | 6.06 | 2840.17 | 26.8 |

<details>
<summary>Test commands</summary>

```bash
/home/user/workspace/q38rocm/engine/bin/llama-server -m /home/user/workspace/Qwen3.8-27B-ROCmFP4-FAST.gguf -dev ROCm0 -ngl 99 -fa on -c 256000 -b 2048 -ub 1024 -t 16 -ctk q8_0 -ctv q8_0 --no-mmap --host 0.0.0.0 --port 8000 --spec-type draft-mtp --spec-draft-n-max 4 --spec-draft-p-min 0.0
```

</details>

### Inference engine

- Framework: `llama.cpp` (`julianmb/q38rocm` fork)
- Build: not recorded
- Source: https://github.com/julianmb/q38rocm
