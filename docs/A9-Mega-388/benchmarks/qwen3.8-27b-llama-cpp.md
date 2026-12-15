# Qwen3.8-27B with llama.cpp — A9 Mega 388

Recorded on physical GEEKOM A9 Mega 388 hardware. This page contains **7 measurements**.

[Device and system configuration](../README.md#1-device-and-hardware-configuration) · [Measurement definitions](../../methodology.md) · [CSV snapshot](../test-records.csv)

## Single device

Model: `Qwen3.8-27B-UD-Q4_K_XL-GGUF (17.6GB)`.

- Acceleration: `Yes(MTP) N=4`
- Records: 7

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 3000 | 0.44 | 291.89 | 20.24 | 148.66 | 39.07 |
| 8K | 727 | 24.54 | 333.83 | 21.3 | 58.67 | 39.12 |
| 16K | 2131 | 52.44 | 312.45 | 19.53 | 161.55 | 39.19 |
| 32K | 854 | 109.55 | 299.12 | 16.87 | 160.17 | 39.66 |
| 64K | 3000 | 268.94 | 243.68 | 12.86 | 502.22 | 41.09 |
| 128K | 2195 | 646.85 | 202.63 | 9.88 | 869.02 | 40.25 |
| 256K | 3000 | 1780.14 | 147.26 | 6.06 | 2275.19 | 41.14 |

<details>
<summary>Test commands</summary>

```bash
./llama-server -m /home/user/Qwen3.8-27B-UD-Q4_K_XL.gguf -ngl 99 --spec-type draft-mtp --spec-draft-n-max 4 -c 256000 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --host 127.0.0.1 --port 8080
```

</details>

### Inference engine

- Framework: `llama.cpp`
- Build: `b11065`
- Source: https://github.com/ggml-org/llama.cpp/releases?page=31#release-b11065
