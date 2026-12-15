# A9 Mega 388 — Local LLM benchmarks

Benchmarks measured on physical GEEKOM A9 Mega 388 hardware. Select a report by model and inference engine below. For the device shortlist, see the [root README](../../README.md#5-recommended-models-by-device).

## 1. Device and hardware configuration

| Item | Configuration |
| --- | --- |
| Device model | GEEKOM A9 Mega 388 |
| Processor | AMD Ryzen AI MAX+ 388 |
| Graphics | Radeon 8060S |
| Memory bandwidth | 256 GB/s |
| Memory | 64 GB |
| Operating system | Ubuntu 26.04 |
| Graphics driver | 31.50.0.0 |
| ROCm version | 10.0.0 |

## Benchmark reports

| Model | Engine | Deployment / configuration | Measurements | Report |
| --- | --- | --- | ---: | --- |
| Qwen3.8-Flash-Next IQ3_S / Q4_K_XL | Strata | Single device; SSD-backed; MTP N=4 / off | 28 | [Results and commands](./benchmarks/qwen3.8-flash-next-strata.md) |
| Qwen3.8-Flash-Next Q4_K_XL | llama.cpp | Dual / triple node; MTP N=2 | 10 | [Results and commands](./benchmarks/qwen3.8-flash-next-llama-cpp.md) |
| Qwen3.8-27B Q4_K_XL | llama.cpp | Single device; MTP N=4 | 7 | [Results and commands](./benchmarks/qwen3.8-27b-llama-cpp.md) |
| Gemma-4-31B q4_0 | llama.cpp | Single device; no acceleration | 5 | [Results and commands](./benchmarks/gemma-4-31b-llama-cpp.md) |
| Qwen3.6-35B-A3B Q4_K_M | llama.cpp | Single device; MTP N=2 | 7 | [Results and commands](./benchmarks/qwen3.6-35b-a3b-llama-cpp.md) |
| MiniCPM5-2B Q4_K_M | llama.cpp | Single device; no acceleration | 6 | [Results and commands](./benchmarks/minicpm5-2b-llama-cpp.md) |

**Total: 63 measurements.** These are measured records, not a quality ranking. Recommendation choices remain in the root README.

## CSV snapshot scope

[test-records.csv](./test-records.csv) contains **63 measurements**: 35 llama.cpp and 28 Strata. Model names in this legacy snapshot include deployment information; use the matching report for engine versions and commands.

## Reading and reproducing results

- [Measurement definitions and comparison rules](../methodology.md)
- [Strata engine notes](../engines/strata.md)
- [llama.cpp engine notes](../engines/llama-cpp.md)
- [DwarfStar engine notes](../engines/dwarfstar.md)
- [Setup and download scripts](../../scripts/README.md)
- [Documentation index](../README.md)
