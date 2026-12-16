# Documentation

Start with the [root README](../README.md) for model recommendations and headline performance. Use the device pages for hardware and system configuration, then open the report for the exact model, inference engine, and deployment you want to inspect.

## Device benchmarks

| Device | Memory | Published measurements | Reports |
| --- | --- | ---: | --- |
| A9 Mega 395 | 128 GB | 70 | [Device configuration and benchmark index](./A9-Mega-395/README.md) |
| A9 Mega 388 | 64 GB | 63 | [Device configuration and benchmark index](./A9-Mega-388/README.md) |

The 133 measurements include different quantizations, engines, deployments, and acceleration settings. They are not repeated samples of one identical test.

## Video generation

- [Video-generation module](./video-generation/README.md) — MiniMax H3 2-step DWD text-to-video measurements on the A9 Mega 395; a separate workload from the LLM benchmarks

## How to read the results

- [Methodology and metric definitions](./methodology.md)
- [Strata](./engines/strata.md) — memory-resident and SSD-backed Qwen3.8-Flash-Next
- [llama.cpp](./engines/llama-cpp.md) — single-device and RPC deployments, including the q38rocm fork
- [DwarfStar / ds4](./engines/dwarfstar.md) — two-node DeepSeek pipeline
- [Setup and download scripts](../scripts/README.md)

Each device's `benchmarks/` folder contains the measurements, configuration details, recorded commands, and limitations for a model and engine. Existing CSV snapshots remain in the device folders; their scope is stated on each device page. The benchmark reports include results that are absent from those snapshots.

## Maintenance

- [Updating benchmark documentation](./maintainers/updating-benchmarks.md)
- [Public release checklist](./maintainers/publishing-checklist.md)
- [QA handoff template](./maintainers/qa-handoff-template.md)
- [Contributing measurements and reproductions](../CONTRIBUTING.md)

Hardware and system specifications live on the device pages. Shared measurement definitions live in the methodology, engine-specific notes live in `engines/`, and figures live in `images/`.
