# Updating benchmark documentation

Keep the original test workbook local as the internal raw record. Extract the measurements needed for a report when updating it. Do not commit the workbook, link to it from published pages, or require it for public documentation checks. No separate public data directory is maintained.

## Where changes belong

| Content | Location |
| --- | --- |
| Recommendations and headline results | Root README |
| Hardware/system profile and report index | Each device README |
| Measurements, recorded commands, and interpretation | Device `benchmarks/<model>-<engine>.md` |
| Shared definitions and comparison rules | `docs/methodology.md` |
| Engine-specific prerequisites and recorded builds | `docs/engines/` |
| Existing convenience CSV snapshots | Device folders, with their scope stated on the device page |
| Charts | `docs/images/` |
| Release and QA procedures | `docs/maintainers/` |

## Update procedure

1. Select the source measurements for the exact device, model file and size, quantization, engine/build, deployment, residency, acceleration, and context settings. Keep missing fields explicitly unavailable.
2. Add or update the matching benchmark page. Preserve output token counts, TTFT, prefill, decode, end-to-end time, original memory notation, and recorded commands where available. A public reader should not need the internal source file to understand the report.
3. Keep source measurements unchanged when moving or reformatting a table. If a label conflicts with a launch command, check the original record before correcting it. Do not infer missing revisions, dates, cache state, or memory-accounting definitions.
4. Update the device index and measurement count. When changing an existing CSV snapshot, reconcile it with the report and update its stated scope; do not describe a partial snapshot as the full device archive.
5. Update root recommendations only when relevant. Use 128-token input for headline decode/TTFT and 32K input for headline prefill, with the selected configuration held fixed. Keep IQ3 and Q4 results distinct.
6. Update affected charts, captions, engine notes, and setup instructions. Retain older configurations as explicitly labeled historical records.
7. Run `python scripts/validate-docs.py` from the repository root and inspect the diff. Confirm that no original workbook is tracked and no published link targets an internal file.

Hardware and system profile changes require new evidence. Moving a benchmark page does not justify changing those values. Recorded launch commands do not establish that an installation guide or a new reproduction has been verified.

## Benchmark page contents

Include a short outcome, the test configuration, measured result tables, launch commands, coverage/missing fields, and related reports. Link to the device profile and shared methodology rather than duplicating their full text. State which settings differ before presenting a comparison ratio.

For new runs, capture test date, engine and model revisions, SSD details, prompts, measurement tool, sampling settings, cache state, power profile, node configuration, and repeated measurements when available. Preserve failures and distinguish them from untested scenarios.

## Existing CSV snapshots

The 395 CSV contains 37 earlier llama.cpp measurements. The 388 CSV contains 63 measurements across llama.cpp and Strata. They are retained as convenience exports; the internal workbook remains the raw record, and newer report measurements need not be duplicated into another dataset. These files are UTF-8 and can be opened in spreadsheet software.
