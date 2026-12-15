# DeepSeek-V4-Flash with llama.cpp — A9 Mega 395

Recorded on physical GEEKOM A9 Mega 395 hardware. This page contains **18 measurements**.

[Device and system configuration](../README.md#1-device-and-hardware-configuration) · [Measurement definitions](../../methodology.md) · [CSV snapshot](../test-records.csv)

## Single device

Model: `DeepSeek-V4-Flash-0731-UD-Q2_K_XL-GGUF (96.8 GB)`.

- Deployment: single device
- Acceleration: `No`
- Records: 6

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 1641 | 0.99 | 129.24 | 14.71 | 112.55 | 112.96 |
| 8K | 368 | 58.14 | 140.9 | 14.65 | 83.26 | 112.86 |
| 32K | 242 | 302.15 | 108.45 | 12.87 | 320.95 | 112.99 |
| 64K | 452 | 741.94 | 88.33 | 11.61 | 780.88 | 113.12 |
| 128K | 1735 | 2098.83 | 62.45 | 9.71 | 2277.51 | 113.14 |
| 256K | 472 | 7237.55 | 36.22 | 7.16 | 7303.47 | 114.12 |

<details>
<summary>Test commands</summary>

```bash
./llama-server --model /home/user/UD-Q2_K_XL/DeepSeek-V4-Flash-0731-UD-Q2_K_XL-00001-of-00003.gguf --ctx-size 256000 --gpu-layers 999 --flash-attn on --threads 16 --host 0.0.0.0 --port 8000 --path /home/user/xiangmu/llama.cpp-master/tools/ui/dist
```

</details>

## Dual-node cascade

Model: `Dual-node cascade DeepSeek-V4-Flash-0731-UD-Q2_K_XL-GGUF (96.8 GB)`.

- Acceleration: `No`
- Records: 6

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 1553 | 0.99 | 129.87 | 14.21 | 110.27 | 60.72/56.98 |
| 8K | 233 | 45.59 | 179.68 | 13.74 | 62.55 | 60.52/56.97 |
| 32K | 2135 | 242.24 | 135.27 | 12.48 | 413.32 | 60.71/56.97 |
| 64K | 419 | 584.57 | 112.11 | 11.06 | 622.45 | 60.73/56.98 |
| 128K | 478 | 1671.41 | 78.42 | 9.09 | 1724 | 61.06/56.98 |
| 256K | 712 | 4940.52 | 53.06 | 7.21 | 5039.27 | 61.59/57.21 |

<details>
<summary>Test commands</summary>

```bash
Host start command: ./llama-server   --model /home/user/UD-Q2_K_XL/DeepSeek-V4-Flash-0731-UD-Q2_K_XL-00001-of-00003.gguf   --ctx-size 256000   --gpu-layers 999   --flash-attn on   --threads 16   --rpc 192.168.10.30:50052  --host 0.0.0.0 --port 8000  --path /home/user/xiangmu/llama.cpp-master/tools/ui/dist
Worker start command: ./ggml-rpc-server -H 0.0.0.0 -p 50052
```

</details>

## Triple-node cascade

Model: `Triple-node cascade DeepSeek-V4-Flash-0731-UD-Q2_K_XL-GGUF (96.8 GB)`.

- Acceleration: `No`
- Records: 6

| Input length | Output length | TTFT (s) | Prefill (tokens/s) | Decode (tokens/s) | End-to-end (s) | VRAM (GB) |
| --- | --- | --- | --- | --- | --- | --- |
| 128 | 1229 | 1.07 | 119.39 | 13.4 | 92.79 | 47.89/47.70/26.72 |
| 8K | 530 | 51.81 | 158.11 | 12.94 | 92.77 | 47.92/47.62/26.72 |
| 32K | 2481 | 270.27 | 121.24 | 11.75 | 481.42 | 47.88/47.71/26.73 |
| 64K | 417 | 644.09 | 101.75 | 10.37 | 684.3 | 47.94/47.65/26.72 |
| 128K | 873 | 1786.7 | 73.36 | 8.97 | 1884.02 | 48.56/47.65/26.72 |
| 256K | 2265 | 5433.04 | 48.25 | 7.06 | 5753.86 | 48.92/47.65/26.72 |

<details>
<summary>Test commands</summary>

```bash
Host start command: ./llama-server   --model /home/user/UD-Q2_K_XL/DeepSeek-V4-Flash-0731-UD-Q2_K_XL-00001-of-00003.gguf   --ctx-size 256000   --gpu-layers 999   --flash-attn on   --threads 16   --rpc 192.168.10.30:50052,192.168.10.10:50052  --host 0.0.0.0 --port 8000  --path /home/user/xiangmu/llama.cpp-master/tools/ui/dist
Worker start command: ./ggml-rpc-server -H 0.0.0.0 -p 50052
```

</details>

## Coverage note

No 16K measurement was recorded for any of these deployments.
