# NVIDIA PTX — reference guide

Source: [NVIDIA PTX ISA 9.2, April 2, 2026](https://drive.google.com/file/d/16aAjyhR42od2H3k395hHuRUYMMeuhsnV/view). [Source shelf](https://drive.google.com/drive/folders/1aZBuqABEar2u4AN3hW46DwK_vhlPhFk-).

Questions, applied challenges, vocabulary and the source atlas live in the canonical investigation.json and glossary.json. The three [Operational2 frameworks](https://github.com/JadanPoll/FKEN.REA_CaseStudies) govern question, answer and tacit design. The PTX specification describes virtual ISA guarantees; performance examples are hypotheses and illustrative calculations, not measured GPU behavior. A40-class hardware supports an earlier feature set than fifth-generation TensorCore devices: inspect target notes before selecting instructions.

## Continuation

- Inspect the native code and actual GPU counters when investigating register allocation, cache/transaction behavior or throughput. Do not infer those from PTX instruction count alone.
- Test the five composed challenges on a suitable CUDA device. Compare outputs to independent references; vary real dimensions, distributions, precision and target features. Record exact toolchain, device and timings.
- The source atlas indexes 473 printed TOC entries, including multiline headings, not a claim of independently certified complete extraction. Printed pages are not verified PDF offsets. The direct body inspections listed in investigation.json are selective.
- For future navigation audit, begin with a skewed histogram, stale flag, incorrect tail tile, and incompatible tensor instruction target; try reaching the relevant section without its technical name. Reverse-audit tensor memory, memory proxies and texture/surface operations. Texture/surface and newer special-purpose operations are glossary/source leads rather than answered curiosities.
