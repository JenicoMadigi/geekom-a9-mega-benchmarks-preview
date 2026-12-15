# llama.cpp in these benchmarks

The archive includes single-device `llama-server` runs and multi-node RPC runs using `ggml-rpc-server`. The engine build depends on the model and device; the project does not use one universal llama.cpp binary for every benchmark.

## Recorded builds

| Configuration | Recorded build / source |
| --- | --- |
| [395 Qwen3.8-Flash-Next](../A9-Mega-395/benchmarks/qwen3.8-flash-next-llama-cpp.md) | Unsloth `b10909-mix-bea84f7` |
| [388 Qwen3.8-Flash-Next](../A9-Mega-388/benchmarks/qwen3.8-flash-next-llama-cpp.md) | Unsloth `b10830-mix-d5c17a0` |
| [388 Qwen3.6-35B-A3B](../A9-Mega-388/benchmarks/qwen3.6-35b-a3b-llama-cpp.md) and [Qwen3.8-27B Q4](../A9-Mega-388/benchmarks/qwen3.8-27b-llama-cpp.md) | Upstream `b11065` |
| [395 Qwen3.8-27B FP4-FAST](../A9-Mega-395/benchmarks/qwen3.8-27b-q38rocm.md) | `julianmb/q38rocm` fork; build not recorded |
| DeepSeek, Gemma, and MiniCPM runs | Exact build not recorded in their reports |

Use the model's report for its full command, deployment, draft model, and acceleration settings. The older Qwen3.8-Flash-Next runs use MTP N=2; that differs from the newer Strata MTP N=4 configurations.

## Reproduction

The [setup and download scripts](../../scripts/README.md) prepare the listed Ubuntu environment, model downloads, and selected recorded llama.cpp profiles. They do not cover every fork or model runtime. Windows-style commands in an individual report should not be interpreted as evidence of a Linux execution environment.

The multi-node records use RPC addresses specific to the original test network. Adapt the addresses and file paths, and start the worker before the host. Run-to-run comparisons must retain the node count and settings; see the [methodology](../methodology.md).
