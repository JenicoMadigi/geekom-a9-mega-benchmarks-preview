# A9 Mega 395 — Local LLM benchmarks

Benchmarks measured on physical GEEKOM A9 Mega 395 hardware. Select a report by model and inference engine below. For the device shortlist, see the [root README](../../README.md#5-recommended-models-by-device).

## 1. Device and hardware configuration

| Item | Configuration |
| --- | --- |
| Device model | GEEKOM A9 Mega 395 |
| Processor | AMD Ryzen AI MAX+ 395 |
| Graphics | Radeon 8060S |
| Memory bandwidth | 256 GB/s |
| Memory | 128 GB |
| Operating system | Ubuntu 26.04 |
| Graphics driver | 31.50.0.0 |
| ROCm version | 10.0.0 |

## Benchmark reports

| Model | Engine | Deployment / configuration | Measurements | Report |
| --- | --- | --- | ---: | --- |
| Qwen3.8-Flash-Next Q4_K_XL | Strata | Single device; memory-resident / SSD-backed; MTP N=4 / off | 28 | [Results](./benchmarks/qwen3.8-flash-next-strata.md) |
| Qwen3.8-Flash-Next Q4_K_XL | llama.cpp | Single device / dual-node; MTP N=2 | 12 | [Results and commands](./benchmarks/qwen3.8-flash-next-llama-cpp.md) |
| DeepSeek-V4-Flash Q2_K_XL | llama.cpp | Single / dual / triple node | 18 | [Results and commands](./benchmarks/deepseek-v4-flash-llama-cpp.md) |
| DeepSeek-V4-Flash IQ2 | DwarfStar / ds4 | Two-node pipeline | 5 | [Results and commands](./benchmarks/deepseek-v4-flash-dwarfstar.md) |
| Qwen3.8-27B FP4-FAST | llama.cpp / q38rocm | Single device; MTP N=4 | 7 | [Results and commands](./benchmarks/qwen3.8-27b-q38rocm.md) |

**Total: 70 measurements.** These are measured records, not a quality ranking. Recommendation choices remain in the root README.

## CSV snapshot scope

[test-records.csv](./test-records.csv) contains the **37 earlier llama.cpp measurements**, including the q38rocm fork. It does not include the 28 Strata or five DwarfStar measurements. Those results are published in their benchmark reports.

## Reading and reproducing results

- [Measurement definitions and comparison rules](../methodology.md)
- [Strata engine notes](../engines/strata.md)
- [llama.cpp engine notes](../engines/llama-cpp.md)
- [DwarfStar engine notes](../engines/dwarfstar.md)
- [Setup and download scripts](../../scripts/README.md)
- [Documentation index](../README.md)
