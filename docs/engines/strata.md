# Strata in these benchmarks

Strata is used here to run Qwen3.8-Flash-Next with Q4_K_XL and IQ3_S weights on a single device. The recorded engine is Strata 0.2.2; the 395 launch paths identify the `0.2.2-100400` build. No commit hash is recorded. [Upstream project](https://github.com/Niko1221/Strata)

## Recorded configurations

| Device | Expert residency | Acceleration | Measurements |
| --- | --- | --- | ---: |
| [395](../A9-Mega-395/benchmarks/qwen3.8-flash-next-strata.md) | Memory-resident and SSD-backed | MTP N=4 and MTP/suffix off, Q4_K_XL | 28 |
| [388](../A9-Mega-388/benchmarks/qwen3.8-flash-next-strata.md) | SSD-backed | MTP N=4 and MTP/suffix off, for both models | 28 |

All these groups cover 128, 4K, 8K, 16K, 32K, 64K, and 128K input labels with an INT8 KV cache and `--max-context 256000`. No 256K Strata measurement is recorded.

The 395 memory-resident runs use `--resident-experts`; its SSD-backed runs use `--mmap-experts`. The 388 commands use different cache and residency options. The 395 report lists runtime settings, and the 388 report includes recorded commands. Use the settings for the relevant device when reproducing results.

## Interpretation

SSD-backed weights allow the recorded 111.4 GB Q4 model to run on the 64 GB 388. This establishes the measured configuration, not a claim that the entire model fits in physical memory. Storage performance and cache state can affect the results, and the SSD specifications were not recorded.

The IQ3_S and Q4_K_XL results use different quantizations. Their throughput does not establish equal output quality. See the [methodology](../methodology.md) for comparison and memory-accounting limits.

The [setup scripts](../../scripts/README.md) do not currently install Strata or prepare its packs, expert profile, and MTP assets. The recorded launch commands in the 388 report assume those prerequisites are already available.
