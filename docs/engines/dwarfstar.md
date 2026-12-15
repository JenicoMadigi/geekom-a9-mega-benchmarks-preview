# DwarfStar / ds4 in these benchmarks

The [A9 Mega 395 DwarfStar report](../A9-Mega-395/benchmarks/deepseek-v4-flash-dwarfstar.md) contains five measurements using `DeepSeek-V4-Flash-IQ2.gguf` (86.7 GB). The recorded engine commands are `ds4` and `ds4-server` with the ROCm backend. An exact engine build or commit is not recorded. [Upstream project](https://github.com/antirez/ds4)

## Recorded deployment

The test uses a two-node pipeline: the coordinator hosts layers `0:20` and the worker hosts `21:output`. Both commands configure `--ctx 256000`; measured input labels are 8K, 16K, 32K, 64K, and 128K. Memory readings are reported in host / worker order.

This configuration differs from the llama.cpp RPC deployments. It also uses IQ2 weights rather than the 96.8 GB Q2_K_XL weights in the llama.cpp DeepSeek report. Its comparison tables describe complete configurations, not an engine-only benchmark.

The [setup scripts](../../scripts/README.md) do not install DwarfStar or download this IQ2 model. Use the report's commands as a record of the tested deployment and supply the matching engine, model files, dependencies, and network configuration before reproduction. See the [methodology](../methodology.md) for shared definitions and limitations.
