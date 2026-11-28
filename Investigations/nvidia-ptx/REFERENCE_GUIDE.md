# NVIDIA PTX — persistent ISA reference guide

**Exact source:** [PTX ISA, NVIDIA Release 9.2, April 2, 2026](https://drive.google.com/file/d/16aAjyhR42od2H3k395hHuRUYMMeuhsnV/view) · [Drive source shelf](https://drive.google.com/drive/folders/1aZBuqABEar2u4AN3hW46DwK_vhlPhFk-) · [Investigation and source atlas](investigation.json) · [Independent glossary](glossary.json).

Use this guide when a GPU program surprises you, you need to find the precise ISA contract, or you want to discover an unfamiliar GPU capability without reading the entire specification. The canonical investigation already indexes **14 chapter starts and 459 subsection starts (473 entries)**, with 15 ordinary curiosities and 5 composed applied challenges. There is no need to extract the contents again simply to investigate another question.

**Page convention:** every page below is a printed page start from the Release 9.2 PDF's indexed contents, not a PDF viewer offset. This guide uses the existing catalog and passage-inspection records. † marks a passage recorded as inspected in the owning question; unmarked entries are TOC leads. Neither is a claim of a GPU experiment or an independently verified deep link.

## What the specification can and cannot tell you

PTX is the virtual instruction-set contract between a code generator and the target-specific compilation stage. It can answer questions about what an instruction means, how lanes participate, where operands reside, what ordering an operation guarantees, and which ISA/architecture features an operation requires. It does not specify the exact native SASS instruction stream, physical register allocation, memory transactions, occupancy or measured throughput of your kernel.

Keep three layers separate: **algorithm and data layout → PTX semantics and target requirements → native implementation and observed behavior**. The same valid PTX can be lowered differently on different devices. An A40-class GPU is not a target for every instruction documented in Release 9.2; inspect each instruction's PTX ISA and target ISA notes before committing to a design.

## Problem → mechanism → exact source

| What I want to understand | Distinction that matters | Retrieve first (printed starts) |
| --- | --- | --- |
| Why can the same GPU program survive a new generation of NVIDIA chips? | Virtual instruction contract vs target-native code and feature requirements | §1.2, p. 10 †; §11.1.1, p. 807; §11.1.2, p. 808 |
| How do a million pixels get assigned to GPU threads without a million separate programs? | One kernel, many thread identities; CTA and cluster cooperation boundaries | §2.2, p. 13; §2.2.1, p. 13; §2.2.2, p. 14; §10.1, p. 776; §10.2, p. 777 †; §10.6, p. 780 |
| What happens when half the threads in a warp take a different branch? | SIMT active subsets vs independent thread scheduling and explicit participation | §3.1, p. 19; §3.2, p. 21 †; §9.3, p. 122; §9.5, p. 128 |
| Why can giving each GPU thread more temporary variables make the whole kernel slower? | Virtual registers vs native allocation, residency and spill traffic | §5.1.1, p. 34; §5.1.5, p. 36; §6.6, p. 96; §11.4.1, p. 826 |
| Can the same pointer refer to global memory in one call and shared memory in another? | State-space membership vs generic address representation and conversion | §5.1, p. 33; §6.4.1.1, p. 93 †; §9.7.9.20, p. 295 † |
| Why can reading the same matrix sideways be much slower than reading it row by row? | Lane-address geometry vs shared-memory layout, alignment and staging | §2.3, p. 15; §3.3, p. 21; §5.4.5, p. 53; §5.5.7, p. 78; §9.7.13.1, p. 379 † |
| Can I fix a stale GPU read by changing the cache modifier on a load? | Cache policy vs memory-ordering guarantees | §9.7.9.1, p. 254 †; §8.8, p. 109 †; §8.9.4, p. 111 |
| Could a GPU fetch a whole convolution window without every thread computing its own addresses? | Tensor descriptor, access mode and boundary behavior vs explicit scalar address generation | §5.5.3, p. 58; §5.5.4, p. 62; §5.5.7, p. 78; §5.5.8, p. 89; §9.7.9.25, p. 313 † |
| Can 32 threads sum their numbers without writing them all into shared memory? | Lane-to-lane register exchange vs shared-memory communication; valid participation | §9.7.9.6, p. 263 †; §9.7.13.1, p. 379 † |
| What happens if a thousand threads try to increment the same histogram bin? | Atomic correctness vs contention; local or warp aggregation | §9.7.13.5, p. 388 †; §9.7.13.6, p. 393; §9.7.13.10, p. 403 †; §9.7.13.1, p. 379 † |
| How can a GPU thread know that another thread's data is actually ready? | Publication, scope, proxy and ordering vs merely executing a write or fence | §8.5, p. 107; §8.6, p. 108; §8.8, p. 109 †; §8.9.4, p. 111; §9.7.13.4, p. 385 †; §9.7.9.8, p. 267; §9.7.9.11, p. 276 |
| Why can two GPUs produce slightly different answers to the same dot product? | Input representation, rounding, fusion and reduction order | §5.2.3, p. 42; §6.5.2, p. 96; §9.7.3.6, p. 178; §9.7.4, p. 206 †; §9.7.5, p. 226 |
| Can the GPU load tomorrow's tile while it computes today's tile? | Issuing a transfer vs completion, visibility and safe buffer reuse | §9.7.9.25, p. 313 †; §9.7.13.15, p. 408 †; §9.7.15.7, p. 624 |
| How can one matrix multiply instruction involve dozens of threads? | Collective operand layout and issue/completion contract across tensor instruction families | §9.7.14.5, p. 456 †; §9.7.15.1, p. 575; §9.7.15.5, p. 577; §9.7.16.1, p. 628 † |
| Can a GPU avoid multiplying by zeros without becoming slower from bookkeeping? | Supported structured sparsity and metadata vs arbitrary zeros; packing cost | §9.7.14.6, p. 538 †; §9.7.15.6, p. 609 |

The links between questions, their actual answers and source records remain in [investigation.json](investigation.json). This table is a reading aid, not another question hierarchy.

## Capability factorization: how the machinery composes

| Independent decision | Contract | PTX sections | What changes the engineering decision |
| --- | --- | --- | --- |
| Work mapping | Element/warp/CTA/cluster; index ownership and tail handling | §2.2, p. 13; §3.1, p. 19; §10.1, p. 776; §10.2, p. 777; §10.6, p. 780 | Every valid element is owned as intended; odd dimensions do not drop or duplicate output. |
| Native realization | Virtual registers and instructions vs target compilation and physical resources | §1.2, p. 10; §5.1.1, p. 34; §6.6, p. 96; §11.4.1, p. 826 | Compare SASS, actual registers/spills, target and timings rather than counting PTX instructions. |
| Data movement | State-space and address validity; lane layout, alignment, tile descriptors | §5.1, p. 33; §6.4.1.1, p. 93; §5.4.5, p. 53; §5.5.8, p. 89 | Keep the mathematical operation fixed and vary stride/layout; distinguish invalid accesses from inefficient ones. |
| Communication and ordering | Participation, rendezvous, atomicity, ordering, scope and proxy are separate contracts | §8.5, p. 107; §8.6, p. 108; §8.8, p. 109; §9.7.13.1, p. 379; §9.7.13.5, p. 388 | A correctly scoped release/acquire handoff and a barrier solve different problems; inspect memory visibility and progress separately. |
| Arithmetic representation | Format, accumulation precision, rounding, reduction order and sparsity | §5.2.3, p. 42; §6.5.2, p. 96; §9.7.3.6, p. 178; §9.7.14.6, p. 538 | Separate quantized-input error from accumulation error; test cancellation and nonideal input distributions. |
| Overlapping engines | Copy issue/completion, buffer ownership, collective MMA, consumer completion | §9.7.9.25, p. 313; §9.7.13.15, p. 408; §9.7.14.5, p. 456; §9.7.15.5, p. 577; §9.7.16.1, p. 628 | A buffer cannot be read before arrival or overwritten before its consumers finish; measure overlap and resources on the actual target. |

For a tiled matrix kernel, the dependencies become concrete: map outputs to threads or collectives; decide operand layout and storage; transfer tiles; establish arrival and ownership; issue a compatible arithmetic operation; wait for its result before recycling storage; write back under the correct boundary guards. Changing the matrix engine can change the required layout, issue granularity, synchronization and physical resources together. A faster arithmetic instruction does not establish a faster kernel if the operands cannot arrive at its required rate.

## Complete chapter index

| Chapter | Title | Printed start | Use when… |
| --- | --- | --- | --- |
| 1 | Introduction | 9 | What PTX is and why a virtual ISA exists |
| 2 | Programming Model | 13 | Thread hierarchy, grid/CTA/cluster and memory hierarchy |
| 3 | PTX Machine Model | 19 | SIMT, independent scheduling and on-chip shared memory |
| 4 | Syntax | 23 | Writing and reading valid PTX source |
| 5 | State Spaces, Types, and Variables | 33 | State spaces, data types, variables, alignment and tensor descriptors |
| 6 | Instruction Operands | 91 | Operand typing, addressing, conversion, costs |
| 7 | Abstracting the ABI | 99 | Function declarations, variadic functions and stack allocation |
| 8 | Memory Consistency Model | 103 | Scope, proxies, acquire/release and ordering axioms |
| 9 | Instruction Set | 121 | Exact instruction syntax, semantics, version and target restrictions |
| 10 | Special Registers | 775 | Thread, lane, block, cluster, SM and timing identities |
| 11 | Directives | 807 | Module, function, resource, debugging and cluster declarations |
| 12 | Descriptions of .pragma Strings | 849 | Compiler hints, including unroll and spilling pragmas |
| 13 | Release Notes | 855 | Historical ISA changes and introduction of features |
| 14 | Notices | 889 | Legal and trademark notices |

## Instruction family index (§9.7)

The instruction-set chapter occupies most of the document. The following table is the complete family-level index, not a list of questions to generate. Individual opcode and variant locators remain in the canonical subsection catalog.

| Section | Instruction family | Printed start |
| --- | --- | --- |
| 9.7.1 | Integer Arithmetic Instructions | 129 |
| 9.7.2 | Extended-Precision Integer Arithmetic Instructions | 160 |
| 9.7.3 | Floating-Point Instructions | 167 |
| 9.7.4 | Half Precision Floating-Point Instructions | 206 |
| 9.7.5 | Mixed Precision Floating-Point Instructions | 226 |
| 9.7.6 | Comparison and Selection Instructions | 231 |
| 9.7.7 | Half Precision Comparison Instructions | 237 |
| 9.7.8 | Logic and Shift Instructions | 242 |
| 9.7.9 | Data Movement and Conversion Instructions | 253 |
| 9.7.10 | Texture Instructions | 348 |
| 9.7.11 | Surface Instructions | 362 |
| 9.7.12 | Control Flow Instructions | 370 |
| 9.7.13 | Parallel Synchronization and Communication Instructions | 378 |
| 9.7.14 | Warp Level Matrix Multiply-Accumulate Instructions | 434 |
| 9.7.15 | Asynchronous Warpgroup Level Matrix Multiply-Accumulate Instructions | 574 |
| 9.7.16 | TensorCore 5th Generation Family Instructions | 628 |
| 9.7.17 | Stack Manipulation Instructions | 746 |
| 9.7.18 | Video Instructions | 750 |
| 9.7.19 | Miscellaneous Instructions | 767 |

## Reverse navigation: source regions that expose useful possibilities

| Source region | Printed locator | What it lets you investigate | Existing evidence |
| --- | --- | --- | --- |
| Generic pointers and address conversion | §6.4.1.1, p. 93 | Can the same pointer refer to global and shared memory? | Inspected |
| Tensor traversal, boundary behavior and layout | §5.5.3.3, p. 60 | Could a GPU fetch convolution windows without scalar address arithmetic? | TOC lead |
| Tensor-map descriptors | §5.5.8, p. 89 | Structured copy; descriptor, stride, boundary and consumer layout | TOC lead |
| Memory proxies | §8.6, p. 108 | Why is a correctly scoped flag alone not sufficient for every access mechanism? | TOC lead |
| Release/acquire | §8.8, p. 109 | Stale reads and cross-block mailbox | Inspected |
| Cache operators | §9.7.9.1, p. 254 | Can a cache modifier repair stale data? | Inspected |
| Warp register exchange | §9.7.9.6, p. 263 | Reduction without shared storage | Inspected |
| Async copy | §9.7.9.25, p. 313 | Tile pipelines and tensor movement | Inspected |
| Texture instructions | §9.7.10, p. 348 | Explore texture addressing and sampling; no dedicated answered curiosity | TOC lead / open |
| Surface instructions | §9.7.11, p. 362 | Explore surface accesses; no dedicated answered curiosity | TOC lead / open |
| Warp reductions | §9.7.13.12, p. 405 | Alternative to manual shuffle reduction; examine supported types/operations | TOC lead / open |
| Memory barriers with completion tracking | §9.7.13.15, p. 408 | Tile pipeline completion and buffer ownership | Inspected |
| Block scaling for mma.sync | §9.7.14.3, p. 439 | Explore scale factors and their numerical/representation costs; no dedicated answer | TOC lead / open |
| Structured sparse matrix multiplication | §9.7.14.6, p. 538 | Can hardware skip zeros profitably? | Inspected |
| Warpgroup asynchronous matrix multiplication | §9.7.15.5, p. 577 | How can one instruction involve many threads? | TOC lead |
| Tensor memory | §9.7.16.1, p. 628 | Fifth-generation matrix-engine storage; compare with warp-level fragments | Inspected |
| Fifth-generation memory consistency | §9.7.16.6, p. 657 | Explore completion/visibility of tensor operations; detailed route still open | TOC lead / open |
| Stack manipulation | §9.7.17, p. 746 | Explore device-side stack behavior and ABI; no dedicated answered curiosity | TOC lead / open |
| Cluster launch control | §9.7.13.17, p. 430 | Explore cluster-level dynamic work coordination; no dedicated answered curiosity | TOC lead / open |
| Performance-tuning directives | §11.4, p. 825 | Native resource allocation and launch constraints | TOC lead |
| ISA release changes | §13.1, p. 863 | Find whether an operation exists in the specified ISA version; target notes still decide compatibility | TOC lead / open |

Further discovery targets include special registers in Chapter 10, function/ABI machinery in Chapter 7, texture/surface access, and newer tensor/cluster operations. Their presence in the index is not evidence that the investigation has answered them. Let a real curiosity or application determine which deserve deeper treatment.

## Selected source passages already examined

The following are the unique passage locators recorded as inspected by the existing investigation. The owning nodes preserve the substantive explanation and its qualifications.

| Section | Source heading | Printed start | Owning question IDs |
| --- | --- | --- | --- |
| 1.2 | Goals of PTX | 10 | PTX-CURI-PORT |
| 3.2 | Independent Thread Scheduling | 21 | PTX-CURI-DIVERGE |
| 6.4.1.1 | Generic Addressing | 93 | PTX-CURI-ADDR |
| 8.8 | Release and Acquire Patterns | 109 | PTX-CURI-CACHE, PTX-CURI-ORDER |
| 9.7.4 | Half Precision Floating-Point Instructions | 206 | PTX-CURI-NUM |
| 9.7.9.1 | Cache Operators | 254 | PTX-CURI-CACHE |
| 9.7.9.6 | Data Movement and Conversion Instructions: shfl.sync | 263 | PTX-CURI-SHUFFLE |
| 9.7.9.20 | Data Movement and Conversion Instructions: cvta | 295 | PTX-CURI-ADDR |
| 9.7.9.25 | Data Movement and Conversion Instructions: Asynchronous copy | 313 | PTX-CURI-TENSOR, PTX-CURI-PIPE |
| 9.7.13.1 | Parallel Synchronization and Communication Instructions: bar, barrier | 379 | PTX-CURI-LAYOUT, PTX-CURI-SHUFFLE, PTX-CURI-HIST |
| 9.7.13.4 | Parallel Synchronization and Communication Instructions: membar / fence | 385 | PTX-CURI-ORDER |
| 9.7.13.5 | Parallel Synchronization and Communication Instructions: atom | 388 | PTX-CURI-HIST |
| 9.7.13.10 | Parallel Synchronization and Communication Instructions: match.sync | 403 | PTX-CURI-HIST |
| 9.7.13.15 | Parallel Synchronization and Communication Instructions: mbarrier | 408 | PTX-CURI-PIPE |
| 9.7.14.5 | Matrix multiply-accumulate operation using mma instruction | 456 | PTX-CURI-MMA |
| 9.7.14.6 | Matrix multiply-accumulate operation using mma.sp instruction with sparse matrix A | 538 | PTX-CURI-SPARSE |
| 9.7.16.1 | Tensor Memory | 628 | PTX-CURI-MMA |
| 10.2 | Special Registers: %ntid | 777 | PTX-CURI-THREAD |

## Five composed competence challenges

These are the existing tacits, not additional exercises manufactured for each section. Their worked solutions are in the canonical investigation.

| Applied problem | Machinery that must compose | Discriminating validation |
| --- | --- | --- |
| My image processing pipeline needs a fast transpose of a 4097 × 4099 float image. How do I make reads and writes efficient without corrupting the edges? | Lane mapping → global layout → shared tile → CTA barrier → guarded transposed stores | Compare every element against CPU transpose on 4097 × 4099, thin rectangles and aligned dimensions; compare naive/tiled/padded time and effective bandwidth. |
| A live vision histogram is fast on random images but stalls when a frame is nearly one color. How would I redesign it? | Atomic increments → CTA-private bins → warp key matching → merge | Uniform, skewed and constant data; every bin and total count must agree; measure contention and local storage overhead. |
| My tiled GEMM spends as long loading data as multiplying it. Can I keep its arithmetic unit busy? | Tile movement → double buffering → completion/visibility → collective MMA → safe reuse | Irregular dimensions and independent GEMM result; compare serialized and overlapped timing, actual occupancy and shared-memory use. Model: 25,600 ns vs 14,260 ns, not a measurement. |
| Can one GPU block publish a work item to another without the consumer ever reading half-written data? | Payload store → release publication → compatible acquire → read; separate progress from ordering | Compare separate launches and bounded concurrent publication on a supported GPU. Check stale/partial payload, scheduling progress and scope; repeated success is not a proof. |
| I want a smaller, faster matrix kernel without losing an application's numerical accuracy. How do I choose the precision? | Operand quantization → matrix shape/format → accumulation → application error budget | Use original-input and rounded-input high-precision references; include cancellation, range, ordinary data and packing/conversion costs. |

No GPU execution is claimed. A useful result includes the exact device/SM architecture, toolchain, generated PTX and relevant native code, independent correctness reference, workload and measurement procedure. For throughput, inspect actual resource allocation and profiler observations; for ordering, distinguish the specified guarantee from a passing empirical litmus test.

## Source recovery and continuation

- The canonical section catalog is `sources[id=PTX-9.2].sections`: one flat index of all 473 chapter and subsection starts. The numbered section identifiers encode hierarchy. For an opcode or phrase, search these existing entries first, then open the exact PDF at the printed page and inspect the relevant body and target notes.
- Passage references live on the nodes that use them: `source_id`, section/ref, printed page start and inspection level. Applied challenges reuse those nodes through their existing links. Do not manufacture extra question records to cover TOC headings or glossary entries.
- The existing source-inspection work is selective; the completeness of the original extraction and the printed-to-viewer page mapping remain unverified. The reference guide does not certify every instruction's semantics or the worked challenges.
- To evaluate real retrieval utility, start with a skewed histogram, stale flag, incorrect tail tile or an incompatible tensor instruction and find the relevant source without knowing its technical name. Reverse-test tensor memory, memory proxies, texture/surface instructions and cluster launch control. Record wrong turns and investigate the missing mechanisms rather than counting links.
- Follow [Operational2](https://github.com/JadanPoll/FKEN.REA_CaseStudies/blob/main/Operational2.md), [Operational2B](https://github.com/JadanPoll/FKEN.REA_CaseStudies/blob/main/Operational2B.md) and [Operation2Bminor](https://github.com/JadanPoll/FKEN.REA_CaseStudies/blob/main/Operation2Bminor.md). Keep curiosity-led questions, technical evidence and the independently expandable glossary canonical; this guide is the human-readable interface to the source.
