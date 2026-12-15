# MiniCPM5-2B with llama.cpp — A9 Mega 388

Recorded on physical GEEKOM A9 Mega 388 hardware. This page contains **6 measurements**.

[Device and system configuration](../README.md#1-device-and-hardware-configuration) · [Measurement definitions](../../methodology.md) · [CSV snapshot](../test-records.csv)

## Single device

Model: `MiniCPM5-2B-Q4_K_M.GGUF (1.56GB)`.

- Acceleration: `No`
- Records: 6

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 285 | 0.1 | 1320.23 | 103.1 | 2.86 | 14.81 |
| 8K | 557 | 3.09 | 2654.18 | 87.08 | 9.48 | 15.01 |
| 16K | 2110 | 7.52 | 2179.93 | 75.15 | 35.59 | 15.27 |
| 32K | 1218 | 21.14 | 1550.16 | 61.74 | 40.87 | 16.1 |
| 64K | 2567 | 70.63 | 927.87 | 44.76 | 127.98 | 17.41 |
| 128K | 661 | 255.42 | 513.16 | 29.03 | 278.19 | 17.65 |

<details>
<summary>Test commands</summary>

```bash
./llama-server   -m /home/user/MiniCPM5-2B-Q4_K_M.gguf   --host 127.0.0.1 --port 18083   -c 131072 -b 2048 -ub 512 -ngl 99 -fa on -t 16 -np 1   --warmup
```

</details>

## Recorded limitations

The engine build is not recorded.
