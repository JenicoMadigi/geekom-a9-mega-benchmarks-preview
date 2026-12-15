# Gemma-4-31B with llama.cpp — A9 Mega 388

Recorded on physical GEEKOM A9 Mega 388 hardware. This page contains **5 measurements**.

[Device and system configuration](../README.md#1-device-and-hardware-configuration) · [Measurement definitions](../../methodology.md) · [CSV snapshot](../test-records.csv)

## Single device

Model: `Gemma-4-31B_q4_0-it-GGUF`.

- Acceleration: `No`
- Records: 5

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 1477 | 4.77 | 26.83 | 11.28 | 135.71 | 40.8 |
| 8K | 1986 | 117.82 | 69.53 | 10.2 | 312.53 | 40.8 |
| 16K | 2054 | 266.54 | 61.47 | 9.64 | 479.61 | 40.8 |
| 32K | 1686 | 790.54 | 41.45 | 8.56 | 987.51 | 40.8 |
| 128K | 2489 | 10312.51 | 12.71 | 5 | 10810.31 | 40.8 |

<details>
<summary>Test commands</summary>

```bash
llama-server.exe  -m ..\gemma-4-31b\gemma-4-31B_q4_0-it.gguf --mmproj ..\gemma-4-31b\gemma-4-31B-it-mmproj.gguf  -c 262144 -ngl 99 -ngld 99 -t 12 -np 1 --cont-batching --flash-attn on --host 0.0.0.0 --port 8082 --metrics -lv  3  --fit off
```

</details>

## Recorded limitations

The 256K test failed and produced no usable performance metric. The launch command uses Windows executable and path syntax; the OS for this individual run was not recorded separately from the device profile. Do not assume this command establishes that the run used Ubuntu. The engine build is not recorded.
