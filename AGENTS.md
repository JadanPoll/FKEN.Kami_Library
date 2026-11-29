# Authoring the investigative problem book

Be high density and not filler with your words. Should be in such a way that will maximally activate my neurons

Read [Operational2](https://github.com/JadanPoll/FKEN.REA_CaseStudies/blob/main/Operational2.md), [Operational2B](https://github.com/JadanPoll/FKEN.REA_CaseStudies/blob/main/Operational2B.md), and [Operation2Bminor](https://github.com/JadanPoll/FKEN.REA_CaseStudies/blob/main/Operation2Bminor.md) for question, answer and tacit quality. Generalize the territory, not away from the thing that made us curious. Follow [RSM](https://github.com/JadanPoll/Learning_Visualizations_Taxonomy/blob/main/Navigationals/The_Richer_Scientific_Method.md) when the investigation warrants it, not as a formatting ritual.

## Ordinary book: only two content files and one catalog entry

- `Investigations/<slug>/investigation.json`: the canonical questions, answers, applied challenges and source references. Open the existing book and its optional REFERENCE_GUIDE.md first; do not reindex already inspected sources.
- Adjacent `glossary.json`: independent vocabulary; see [GLOSSARY_SCHEMA.md](GLOSSARY_SCHEMA.md).
- Register a new book once in the `library` array of `rsm-view.json` with `{"id":"<slug>-curiosities","title":"<Book title>","file":"Investigations/<slug>/investigation.json"}`. Use a single concise title; the viewer derives ordinary book projection, reader identity, glossary path and nested family links from registered paths. Preserve an explicit reader identity only where saved annotations require it. Preserve existing IDs and explicit overrides. No second catalog or README list.

Minimal investigation example (illustrative, not a finding):

```json
{
  "id": "example",
  "title": "A book",
  "sources": [{"id":"B1","title":"Book title","url":"https://example.org/book"}],
  "nodes": [{
    "id":"Q1",
    "question":"A recognizable curiosity",
    "answer":["A substantive answer"],
    "references":[{"source_id":"B1","section":"§2.3","printed_page_start":42,"level":"inspected"}]
  }]
}
```

All questions and technical studies live in one `nodes` list. For a new ordinary book, questions appear by default; use `entry:false` for supporting records that should not be in the browser. Use `entry:false` for supporting records. The shared mathematics root retains explicit `entry:true` because its family reader relies on that selection convention. Do not author `curiosity_atlas` in stored investigations. Put saved-ID redirects in optional `redirects`; do not create an atlas merely to group questions. Never store a second entries list. Only add fields when they do real work. Use term_ids for actual retrieval; a worked_solution (same block format as answer) identifies a solved tacit, and applied_challenge:true identifies an unsolved tacit. Do not classify ordinary books into invisible thematic families. Use task_scope:capability_family only for constituent exercises (the reader uses that distinction). Do not author question_type or routine task_scope classifications, empty optional arrays, duplicated corpus kind, timestamps or default glossary paths/schema. Answers may contain strings, {"heading":"..."}, {"code":"..."}. An ordinary question is itself a node. The same is true of a big-picture chapter question, a deeper constituent question and a conditional diagnosis. Do not create parallel navigation machinery or an artificial question simply to group technical records. An open question need not pretend to be answered.

Use `parent_id` for deeper questions and `target_ids` for reuse of independently meaningful canonical nodes, which can themselves own references. The expandable article outline is derived from these links. A larger question is a real chapter question, not a named set or a curated playlist. Give it an answer that explains how the constituent ideas compose when evidence permits; otherwise keep it open with relevant links. Express different observations and conditional alternatives as ordinary linked questions and explanations. Never author `navigation_bridges`, `bridge_ids`, `landscape_views`, or `parent_overrides`. Do not duplicate a record merely to render it in another place. Older question_nodes, answer_branches, fieldwork_nodes and question-specific reading routes must not be reintroduced: ordinary nodes own their candidate_answers, reconstruction probes, source references and target_ids. Cross-links with independent meaning belong in relations. Source identity belongs in sources; a passage belongs on the question or mechanism that actually uses it. Every passage locator uses `references` on its owning record (including conditional choices or an evidence record). For a uniquely indexed passage, use source_id, ref and level (inspected or toc_only); the reader recovers its title and printed start. Supply explicit section/locator, printed_page_start or pages when the catalog does not supply the exact passage or scope; keep uncertainty and ranges. Optional kind distinguishes candidate, certificate or assignment contexts. A new source owns its optional flat `sections` index, using `ref`, `title` and `printed_page_start`; do not repeat the source identity in a separate catalog. Keep source indexes directly in `sources[].sections`; do not introduce `book_landscaplets`. A source-wide `locator_status` applies to its indexed rows unless a row explicitly overrides it; do not repeat the same status on every row. Preserve exceptions, actual source-inspection records, and distinct pagination conventions. Never use source_sections, section_targets, candidate_references, or nested certificate.references for new knowledge. Keep edition, uncertainty, and printed-vs-PDF numbering clear. Performance models and worked examples are not experimental evidence.

## Preserve what matters

- Stable IDs, original valuable wording, meaningful alternatives, source anchors, notes and saved navigation. Keep knowledge canonical; derive presentations. Glossary vocabulary may grow without questions.
- Write answers at the resolution of the question; expose mechanisms and consequential variations. Preserve applied problems that naturally compose constituent machinery. No topic quotas or compulsory metadata. [Optional question types](QUESTION_TYPES.md) are diagnostic only.
- Technical studies, evidence records and source indexes are optional. Historical representations are supported by the viewer for compatibility, not templates for new books. Prefer ordinary answer blocks to separate explanation, distinction, observation, and probe fields; preserve meaningful uncertainty, independent relations, source locators, and practice contracts. For mathematics, existing family-owned research and question_ids must remain scoped; use its REFERENCE_GUIDE.md. For manufacturing, preserve MFG-ISSUE IDs and source pagination distinctions. For robotics, distinguish fixed-wing from multirotor models. Use the appropriate book-specific guide for exact editions and limitations.
- The reader presents Questions, Tacits and Glossary, with direct content first and references at the article end. No canvas, graph traversal or synthetic sections. Read via ordinary scrolling and expandable children. Preserve existing stable IDs and saved links.
- Test real curiosity-to-passage and source-to-curiosity routes, not merely JSON validity. Use [FKEN-16A](https://github.com/JadanPoll/Learning_Visualizations_Taxonomy/blob/main/Navigationals/Fractal_Knowledge_And_Ecosystem_Navigation.md#fken-16a--frustration-to-resource-traversability): try authentic frustrations without knowing the terminology and independently sample valuable source regions. A link is not evidence of applicability; successful navigation is not evidence of tacit competence.
- Keep the root guide short. Book-specific detail belongs with its book, method in the linked frameworks, viewer implementation in the viewer. No AI-facing prose in human-facing material.
