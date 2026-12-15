# Qwen3.8-Flash-Next with Strata on the A9 Mega 395

The **GEEKOM A9 Mega 395 with 128 GB of unified memory** runs Qwen3.8-Flash-Next with Strata in both memory-resident and SSD-backed modes. In these Strata measurements, **UD-Q4_K_XL (111.4 GB) reaches 42.4 tokens/s** at 4K input with multi-token prediction (MTP N=4).

The advantage continues at long context. At **128K input tokens**, memory-resident Q4_K_XL generates **33.2 tokens/s**. Q4_K_XL returns the first token in **111.58 seconds**, compared with **720.61 seconds** in the earlier single-device `llama.cpp` record: an **85% reduction in TTFT**, alongside **2.15× decode throughput**.

## Test setup and coverage

| Item | Recorded configuration |
| --- | --- |
| Device | One GEEKOM A9 Mega 395, AMD Ryzen AI MAX+ 395, Radeon 8060S, 128 GB memory |
| Device environment | Ubuntu 26.04 and ROCm 10.0.0 in the [395 hardware archive](../README.md#1-device-and-hardware-configuration) |
| Strata build | Launch paths identify `Strata-0.2.2-100400` and the `build-halo-100400/strata` executable; no commit hash is recorded |
| Model | `Qwen3.8-Flash-Next-UD-Q4_K_XL.gguf` (111.4 GB) |
| Residency | Memory-resident experts (`--resident-experts`) or SSD-backed experts (`--mmap-experts`) |
| Acceleration | MTP N=4, plus a baseline labeled MTP off / suffix drafting off |
| Context and KV cache | `--max-context 256000`, `--kv int8`; measured inputs from 128 to 128K tokens |
| Coverage | 28 measurements: one model × two residency modes × two acceleration settings × seven input lengths |

The recorded Strata environment uses `strata-rocm100400/scripts/env-100400.sh` and the corresponding ROCm SDK libraries. The device environment above comes from the existing hardware archive.

Decode measures generation speed, prefill measures prompt processing speed, and time to first token (TTFT) measures the wait before the response starts. In the tables below, **baseline** means the MTP-off / suffix-off configuration. Prefill and TTFT columns report the MTP N=4 runs unless labeled baseline.

## Memory-resident performance

### UD-Q4_K_XL, 111.4 GB

| Input tokens | Decode, MTP N=4 (tok/s) | Decode, baseline (tok/s) | Prefill, MTP N=4 (tok/s) | Prefill, baseline (tok/s) | TTFT, MTP N=4 (s) | TTFT, baseline (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 128 | 37.7 | 28.1 | 294 | 299 | 0.46 | 0.46 |
| 4K | 42.4 | 28.0 | 963 | 972 | 4.28 | 4.25 |
| 8K | 38.3 | 28.2 | 1043 | 1067 | 7.88 | 7.71 |
| 16K | 35.8 | 27.2 | 1146 | 1195 | 14.32 | 13.75 |
| 32K | 35.1 | 27.9 | 1212 | 1252 | 27.06 | 26.21 |
| 64K | 31.9 | 27.5 | 1219 | 1241 | 53.79 | 52.85 |
| 128K | 33.2 | 25.4 | 1175 | 865 | 111.58 | 151.57 |

MTP increases recorded decode throughput by **16%–51%**. At 128K, Q4_K_XL generates **31% faster** than its Strata baseline. Its MTP run also records a lower TTFT at that input length (**111.58 s vs 151.57 s**), although prefill and TTFT are close between the two settings at shorter inputs.

## SSD-backed performance

SSD-backed experts reduce the recorded memory readings while retaining **29.1 tokens/s for Q4_K_XL** at 128K input with MTP N=4.

### UD-Q4_K_XL, 111.4 GB

| Input tokens | Decode, MTP N=4 (tok/s) | Decode, baseline (tok/s) | Prefill, MTP N=4 (tok/s) | TTFT, MTP N=4 (s) |
| --- | ---: | ---: | ---: | ---: |
| 128 | 30.4 | 24.1 | 33 | 5.76 |
| 4K | 34.8 | 23.8 | 505 | 8.00 |
| 8K | 30.7 | 24.0 | 709 | 11.67 |
| 16K | 31.1 | 24.0 | 810 | 20.35 |
| 32K | 30.4 | 23.8 | 890 | 36.93 |
| 64K | 28.9 | 23.3 | 870 | 75.45 |
| 128K | 29.1 | 23.3 | 862 | 152.18 |

At 128K, memory residency is **14% faster for Q4_K_XL decode** than the corresponding SSD-backed MTP run.

### Memory readings at 128K input

Memory usage is reported as two-part readings. The accounting of the parenthesized component was not recorded, so these values should not be treated as total physical memory requirements or combined with SSD model sizes.

| Configuration | MTP N=4 reading (GB) | Baseline reading (GB) |
| --- | ---: | ---: |
| Q4_K_XL, memory-resident | 91.26 (+10.14) | 89.91 (+10.23) |
| Q4_K_XL, SSD-backed | 30.50 (+7.60) | 29.05 (+7.67) |

## Comparison with the earlier 395 llama.cpp record

This comparison uses **memory-resident Q4_K_XL with Strata MTP N=4** and the earlier **single-device Q4_K_XL with `llama.cpp` MTP N=2**, both on the 128 GB 395. The earlier engine build is `b10909-mix-bea84f7`. [Earlier measurements](./qwen3.8-flash-next-llama-cpp.md#single-device)

| Input tokens | Strata decode (tok/s) | llama.cpp decode (tok/s) | Strata TTFT (s) | llama.cpp TTFT (s) |
| --- | ---: | ---: | ---: | ---: |
| 128 | 37.7 | 32.43 | 0.46 | 0.97 |
| 8K | 38.3 | 28.48 | 7.88 | 26.96 |
| 16K | 35.8 | 25.88 | 14.32 | 58.33 |
| 32K | 35.1 | 23.58 | 27.06 | 112.14 |
| 64K | 31.9 | 18.06 | 53.79 | 283.41 |
| 128K | 33.2 | 15.45 | 111.58 | 720.61 |

Strata records higher decode throughput and lower TTFT at every shared input length. At 128K, prefill rises from **181.89 to 1175 tokens/s (6.46×)**, and the first-token wait falls from about **12 minutes to 1 minute 52 seconds**. Decode throughput rises from **15.45 to 33.2 tokens/s (2.15×)**.

These figures compare the complete recorded configurations. The engine, MTP implementation and depth, memory handling, and runtime settings differ. They do not isolate an engine-only speedup. The earlier archive has no 4K single-device result.

## Runtime settings and data limits

The following key settings distinguish the tested configurations. See [Full measurements](#full-measurements) for all recorded results.

| Setting | Memory-resident | SSD-backed |
| --- | --- | --- |
| Expert residency | `--resident-experts` | `--mmap-experts` |
| Expert cache | `--expert-cache auto` | `--expert-cache 4096` |
| Prefill | `--prefill auto` | `--prefill auto` |
| Context and KV cache | `--max-context 256000 --kv int8` | `--max-context 256000 --kv int8` |
| VRAM reserve | `--vram-reserve-mib 700` | `--vram-reserve-mib 700` |

MTP runs use `--mtp` and `--spec 4`; baseline runs omit `--mtp` and use `--suffix-draft 0`. The resident MTP runs also use `--mtp-q4 all` and `--mtp-window 8192`. Settings beyond these options vary between runs.

Each configuration has one recorded measurement per input length. Generated output lengths differ between tests, so end-to-end totals should not be used as direct speedup ratios. Test dates, repeated-run variability, output-quality evaluations, and SSD model specifications were not recorded. The configured context limit is 256000, but no 256K Strata measurement is recorded for the 395.

## Full measurements

Each section contains seven measurements.

### Q4_K_XL, memory-resident, MTP N=4

Model: `Qwen3.8-Flash-Next-UD-Q4_K_XL.gguf` (111.4 GB), memory-resident. The seven original remarks below preserve the recorded percentages and counts; the source does not define their metric.

<details>
<summary>Seven measurements</summary>

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM / memory (GB) | Original remarks |
| --- | ---: | ---: | ---: | ---: | ---: | --- | --- |
| 128 | 341 | 0.46 | 294 | 37.7 | 9.48 | 91.31（+10.53） | 53.4%（148/277） |
| 4K | 438 | 4.28 | 963 | 42.4 | 14.58 | 91.28（+10.71） | 65.4%（321/491） |
| 8K | 881 | 7.88 | 1043 | 38.3 | 30.86 | 91.26（+10.96） | 55.3%（280/506） |
| 16K | 735 | 14.32 | 1146 | 35.8 | 34.83 | 91.25（+9.20） | 55.0%（277/504） |
| 32K | 529 | 27.06 | 1212 | 35.1 | 42.11 | 91.25（+10.68） | 56.8%（263/463） |
| 64K | 419 | 53.79 | 1219 | 31.9 | 66.9 | 91.29（+9.76） | 53.0%（419/790） |
| 128K | 460 | 111.58 | 1175 | 33.2 | 125.41 | 91.26（+10.14） | 57.4%（371/646） |

</details>

### Q4_K_XL, memory-resident, MTP and suffix off

Model: `Qwen3.8-Flash-Next-UD-Q4_K_XL.gguf` (111.4 GB), memory-resident, with MTP and suffix drafting disabled. No remarks were recorded for these seven measurements.

<details>
<summary>Seven measurements</summary>

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM / memory (GB) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 128 | 565 | 0.46 | 299 | 28.1 | 20.53 | 89.87（+10.32） |
| 4K | 856 | 4.25 | 972 | 28 | 34.79 | 89.83（+10.80） |
| 8K | 649 | 7.71 | 1067 | 28.2 | 30.69 | 89.81（+11.17） |
| 16K | 760 | 13.75 | 1195 | 27.2 | 41.65 | 89.83（+9.70） |
| 32K | 683 | 26.21 | 1252 | 27.9 | 50.65 | 89.83（+9.70） |
| 64K | 426 | 52.85 | 1241 | 27.5 | 68.3 | 89.87（+10.32） |
| 128K | 573 | 151.57 | 865 | 25.4 | 174.09 | 89.91（+10.23） |

</details>

### Q4_K_XL, SSD-backed, MTP N=4

<details>
<summary>Seven measurements</summary>

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM / memory (GB) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 128 | 332 | 5.76 | 33 | 30.4 | 16.65 | 30.49 (+6.75) |
| 4K | 574 | 8 | 505 | 34.8 | 24.47 | 30.51 (+6.86) |
| 8K | 602 | 11.67 | 709 | 30.7 | 31.24 | 30.66 (+6.76) |
| 16K | 564 | 20.35 | 810 | 31.1 | 38.45 | 30.50 (+6.98) |
| 32K | 528 | 36.93 | 890 | 30.4 | 54.27 | 30.68 (+6.96) |
| 64K | 925 | 75.45 | 870 | 28.9 | 107.42 | 30.51 (+7.30) |
| 128K | 815 | 152.18 | 862 | 29.1 | 180.15 | 30.50 (+7.60) |

</details>

### Q4_K_XL, SSD-backed, MTP and suffix off

<details>
<summary>Seven measurements</summary>

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM / memory (GB) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 128 | 373 | 4.17 | 31 | 24.1 | 19.61 | 29.04 (+6.97) |
| 4K | 886 | 8.47 | 486 | 23.8 | 45.65 | 29.19 (+6.96) |
| 8K | 566 | 12.78 | 643 | 24 | 36.32 | 29.05 (+7.19) |
| 16K | 1086 | 21.4 | 767 | 24 | 66.61 | 29.05 (+7.30) |
| 32K | 504 | 39.62 | 828 | 23.8 | 60.75 | 29.04 (+7.54) |
| 64K | 732 | 78.72 | 833 | 23.3 | 110.09 | 29.05 (+7.66) |
| 128K | 546 | 156.83 | 836 | 23.3 | 180.22 | 29.05 (+7.67) |

</details>

## Related records

- [395 hardware and earlier llama.cpp archive](../README.md)
- [Earlier 395 llama.cpp CSV](../test-records.csv)
- [388 Strata performance summary](../../A9-Mega-388/benchmarks/qwen3.8-flash-next-strata.md)
