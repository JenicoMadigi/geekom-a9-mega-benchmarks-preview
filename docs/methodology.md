# Benchmark methodology

These results were measured on physical GEEKOM A9 Mega devices. Each report identifies its model, inference engine, deployment, acceleration settings, measurements, and recorded launch commands. Hardware and system profiles are maintained on the [395](./A9-Mega-395/README.md#1-device-and-hardware-configuration) and [388](./A9-Mega-388/README.md#1-device-and-hardware-configuration) pages.

## Metric definitions

| Field | Meaning |
| --- | --- |
| Input length | Recorded prompt-length setting, such as 128, 4K, or 32K tokens |
| Output length | Number of tokens actually generated |
| Time to first token, TTFT (s) | Time from sending the request to receiving the first token |
| Prefill (tokens/s) | Prompt-processing throughput |
| Decode (tokens/s) | Generation throughput |
| End-to-end time (s) | Total measured time for the request |
| VRAM / memory (GB) | Reading retained in the notation used by the corresponding test |

Input labels are preserved as recorded. A configured context limit such as `256000` is distinct from a measurement labeled `256K`; the configured limit alone does not establish that a test succeeded at that input length.

## Headline selection

The root README uses **128-token input for generation speed and TTFT**, and **32K input for prompt-processing speed**, for every row. These metrics come from different input settings, rather than one request. Select each value from the same model, engine, deployment, and acceleration configuration specified for that row. If a matching input setting was not measured, mark the value unavailable instead of substituting another context length.

## Comparing configurations

Compare metrics at the same recorded input length. Report differences in model file, quantization, engine version, MTP settings, KV cache, residency mode, and node count alongside the comparison. A ratio between different complete configurations does not isolate the effect of the engine or hardware alone.

Output lengths vary between runs. End-to-end totals therefore represent different amounts of generated output and should not be divided to claim a speedup unless the workloads are matched. Throughput measurements also do not establish output quality or fidelity equivalence between quantizations.

MTP and suffix drafting are separate settings. Use the acceleration description and command from the relevant report; do not assume that a speculative-depth flag alone proves MTP was active.

## Memory readings

Multi-node readings retain node order, such as `host / worker` or `host / worker 1 / worker 2`. They are per-node observations, not automatically a single-device memory requirement.

For the earlier 395 llama.cpp Qwen3.8-Flash-Next run, `base (+additional)` denotes GPU VRAM plus CPU RAM holding N-gram embedding data. That CPU portion can use virtual memory. The Strata reports preserve similar two-part notation, but its accounting was not documented; do not assume the same interpretation or add the components to SSD file size. A model's disk size is distinct from its resident memory footprint.

## Reproduction

1. Open the report for the exact device, model, engine, and deployment.
2. Match the recorded hardware/system profile and software build as closely as possible. Use a run-specific environment when one is recorded.
3. Obtain the named model files and engine dependencies. Adapt local paths and network addresses in the recorded commands.
4. Match prompt length, MTP, KV cache, residency, and other runtime options. Record output length and all measured metrics.
5. Report differences together with configuration details and logs, using [CONTRIBUTING](../CONTRIBUTING.md).

The scripts prepare the documented Ubuntu environment and selected llama.cpp/model downloads. They do not install or reproduce every Strata or DwarfStar configuration. Recorded commands are evidence of the tested setup, not verified installation guides for every environment.

## Coverage and missing information

The Strata groups contain one measurement per configuration and input length. Repeated-run variability, benchmark prompts, cache state, measurement-tool versions, SSD specifications, and some model or engine revisions are not recorded consistently across the archive. Keep missing details explicit; do not infer them from neighboring runs or the word “latest.”

The Gemma 256K test failed and has no usable performance metric. Other missing input lengths are unmeasured, rather than zero throughput. Reports preserve failures and coverage notes where available.

Public benchmark reports contain the extracted results needed to read them. CSV files are convenience snapshots with device-specific scope. Readers do not need internal source documents to follow the published tables and commands.
