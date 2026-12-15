# DeepSeek-V4-Flash on the DwarfStar (ds4) engine — A9 Mega 395

This page records the **DeepSeek-V4-Flash** test data measured on the A9 Mega 395 using the **DwarfStar** inference engine (repository name **ds4**). The full measurements are reproduced in Section 3 below. See the [device page](../README.md#1-device-and-hardware-configuration) for the hardware and system profile, and the [llama.cpp DeepSeek report](./deepseek-v4-flash-llama-cpp.md) for the earlier deployments.

- Engine: **DwarfStar / ds4** — https://github.com/antirez/ds4
- Deployment: two-node pipeline (coordinator + worker) over ROCm
- Records: **5** (8K / 16K / 32K / 64K / 128K input tokens)

> **Scope note**: the DwarfStar engine uses its own model files and its own runtime; it is **not** a drop-in replacement for the `llama.cpp` records in [`test-records.csv`](../test-records.csv). The DeepSeek figures on this page come from a different engine, a different model file, and a different deployment than the DeepSeek rows in [llama.cpp DeepSeek results](./deepseek-v4-flash-llama-cpp.md#single-device). Read Section 4 before comparing them.

## 1. About the DwarfStar (ds4) engine

These runs use `ds4` / `ds4-server` with the ROCm backend and a coordinator/worker pipeline. The exact engine build is not recorded. Shared prerequisites and deployment notes are in the [DwarfStar engine guide](../../engines/dwarfstar.md); metric definitions and comparison rules are in the [methodology](../../methodology.md).

## 2. Test configuration

| Item | Configuration |
| --- | --- |
| Model | `DeepSeek-V4-Flash-IQ2.gguf` (86.7 GB, **IQ2** quantization) |
| Engine | DwarfStar `ds4` / `ds4-server` (ROCm backend) |
| Deployment | Two-node pipeline — coordinator: layers `0:20`; worker: layers `21:output` |
| Context | `--ctx 256000`, measured through 128K input tokens |
| Memory reporting | Recorded per node as `host / worker` (GB) |

**How to read this against the `llama.cpp` DeepSeek record.** The [llama.cpp DeepSeek report](./deepseek-v4-flash-llama-cpp.md) uses **`DeepSeek-V4-Flash-0731-UD-Q2_K_XL` (96.8 GB)**. This page uses the DwarfStar engine with **`DeepSeek-V4-Flash-IQ2` (86.7 GB)**. The engine, the quantization scheme, the file size, and the multi-node mechanism all differ, so the two are not the same test repeated on a different runner.

## 3. Measured results

Values are reproduced exactly as recorded; this page is the published record for these measurements.

<table>
  <thead>
    <tr>
      <th>Model</th>
      <th>Input length</th>
      <th>Output length</th>
      <th>TTFT (s)</th>
      <th>Prefill (tokens/s)</th>
      <th>Decode (tokens/s)</th>
      <th>End-to-end (s)</th>
      <th>Memory host / worker (GB)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="5">DeepSeek-V4-Flash-IQ2</td>
      <td>8K</td>
      <td>78</td>
      <td>21.55</td>
      <td>380.14</td>
      <td>13.44</td>
      <td>28.37</td>
      <td>62.87 / 60.90</td>
    </tr>
    <tr>
      <td>16K</td>
      <td>85</td>
      <td>40.89</td>
      <td>400.23</td>
      <td>13.25</td>
      <td>49.34</td>
      <td>62.93 / 60.96</td>
    </tr>
    <tr>
      <td>32K</td>
      <td>78</td>
      <td>73.60</td>
      <td>442.40</td>
      <td>12.72</td>
      <td>81.75</td>
      <td>63.24 / 61.31</td>
    </tr>
    <tr>
      <td>64K</td>
      <td>135</td>
      <td>153.53</td>
      <td>422.75</td>
      <td>11.62</td>
      <td>166.97</td>
      <td>63.44 / 61.74</td>
    </tr>
    <tr>
      <td>128K</td>
      <td>87</td>
      <td>351.66</td>
      <td>368.44</td>
      <td>10.10</td>
      <td>363.16</td>
      <td>63.48 / 61.53</td>
    </tr>
  </tbody>
</table>

<details>
<summary>Test commands (as recorded)</summary>

```bash
# Worker
./ds4 --rocm -m DeepSeek-V4-Flash-IQ2.gguf --role worker --layers 21:output --coordinator 10.10.10.1 9911 --ctx 256000

# Coordinator / host
./ds4-server --rocm -m /home/user/mode/DeepSeek-V4-Flash-IQ2/DeepSeek-V4-Flash-IQ2.gguf --role coordinator --layers 0:20 --listen 10.10.10.1 9911 --ctx 256000
```

</details>

The two commands start a **two-node pipeline**: the coordinator hosts the first 21 layers (`0:20`) and the worker hosts the remainder (`21:output`), connected over the network at port `9911`. Both nodes report roughly 61–63 GB of memory in use, and prefill throughput stays remarkably flat (368–442 tokens/s) across the whole 8K–128K range.

## 4. Prefill and latency improvement vs the `llama.cpp` record

The clearest signal in the data is **prompt-processing (prefill) speed**. The table below compares the DwarfStar numbers with the `llama.cpp` **dual-node cascade** DeepSeek record from [llama.cpp dual-node DeepSeek results](./deepseek-v4-flash-llama-cpp.md#dual-node-cascade) — the closest like-for-like deployment (two nodes, same context lengths). Prefill and TTFT describe prompt processing, but the quantization, model size, and execution settings also differ. These results compare complete configurations and do not isolate an engine-only speedup.

| Context | DwarfStar prefill (tokens/s) | `llama.cpp` dual-node prefill (tokens/s) | Prefill speed-up | DwarfStar TTFT (s) | `llama.cpp` dual-node TTFT (s) |
| --- | ---: | ---: | :---: | ---: | ---: |
| 8K | 380.14 | 179.68 | ≈ 2.1× | 21.55 | 45.59 |
| 16K | 400.23 | *not tested* | — | 40.89 | *not tested* |
| 32K | 442.40 | 135.27 | ≈ 3.3× | 73.60 | 242.24 |
| 64K | 422.75 | 112.11 | ≈ 3.8× | 153.53 | 584.57 |
| 128K | 368.44 | 78.42 | ≈ 4.7× | 351.66 | 1671.41 |

**What this shows:**

- **Prefill is roughly 2×–4.7× faster**, and the advantage grows with context length: the `llama.cpp` prefill rate degrades under long prompts (179 → 78 tokens/s), while DwarfStar holds steady at 368–442 tokens/s.
- **Time to first token drops by the same factor.** At 128K input tokens, DwarfStar returns the first token in **351.66 s** versus **1671.41 s** in the `llama.cpp` record — about **4.8× lower latency**.
- **End-to-end delay follows the prefill gain.** For long-context requests the prompt-processing time dominates end-to-end latency, so the ~2×–4.7× reduction in TTFT translates directly into a large cut in wall-clock delay on long inputs. (Direct end-to-end totals cannot be compared between the two record sets — see the caveats below.)
- **Decode throughput is broadly similar**, not worse: 13.44 vs 14.21 tokens/s at 8K and 10.10 vs 9.09 tokens/s at 128K. The standout improvement is prefill, not generation.

<details>
<summary>Why the two record sets cannot be compared on end-to-end totals alone</summary>

The `ds4` rows were recorded with very short generations (output length 78–135 tokens), whereas the `llama.cpp` DeepSeek rows generated 233–2135 tokens per request. End-to-end time is dominated by generation whenever the output is long, so the raw totals in the two record sets are not on equal footing. Comparing **prefill rate** and **TTFT** — which depend on the input prompt, not the output length — is the meaningful comparison, and that is where the DwarfStar advantage appears.

</details>

## 5. Reading the results

- **DwarfStar is markedly faster at prompt processing on this hardware.** Across 8K–128K input tokens it sustains 368–442 tokens/s of prefill, versus 78–180 tokens/s for the `llama.cpp` dual-node record — a 2×–4.7× improvement that keeps growing as the prompt gets longer.
- **The measured gain is concentrated in prompt processing.** The recorded ds4 configuration has lower TTFT at every shared input length; this comparison does not establish which individual implementation choice caused the improvement.
- **Generation speed is comparable.** Decode rates are 13.44 versus 14.21 tokens/s at 8K, and 10.10 versus 9.09 tokens/s at 128K, so the improvement is concentrated in prefill/TTFT rather than in token streaming.

## 6. Related files

| File | Description |
| --- | --- |
| [llama.cpp DeepSeek benchmark](./deepseek-v4-flash-llama-cpp.md#single-device) | Earlier single-, dual-, and triple-node DeepSeek measurements |
| [`test-records.csv`](../test-records.csv) | Flat data table of all 37 `llama.cpp` records for the 395 |
| [`../../README.md`](../../../README.md) | Quantization level selection and the measured performance by device |
| https://github.com/antirez/ds4 | DwarfStar (`ds4`) project home (MIT) |
