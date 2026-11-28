# Authoring the investigative problem book

Be high density and not filler with your words. Should be in such a way that will maximally activate my neurons

Read [Operational2](https://github.com/JadanPoll/FKEN.REA_CaseStudies/blob/main/Operational2.md), [Operational2B](https://github.com/JadanPoll/FKEN.REA_CaseStudies/blob/main/Operational2B.md), and [Operation2Bminor](https://github.com/JadanPoll/FKEN.REA_CaseStudies/blob/main/Operation2Bminor.md) for question, answer and tacit quality. Generalize the territory, not away from the thing that made us curious. Follow [RSM](https://github.com/JadanPoll/Learning_Visualizations_Taxonomy/blob/main/Navigationals/The_Richer_Scientific_Method.md) when the investigation warrants it, not as a formatting ritual.

## Ordinary book: only two content files and one catalog entry

- `Investigations/<slug>/investigation.json`: the canonical questions, answers, applied challenges and source references. Open the existing book and its optional REFERENCE_GUIDE.md first; do not reindex already inspected sources.
- Adjacent `glossary.json`: independent vocabulary; see [GLOSSARY_SCHEMA.md](GLOSSARY_SCHEMA.md).
- Register a new book once in `rsm-view.json` with `{"id":"<slug>-curiosities","title":"<Book title>","file":"Investigations/<slug>/investigation.json"}`. Optional short_title; the viewer derives ordinary book projection, reader identity and glossary path. Preserve existing IDs and explicit overrides. No second catalog or README list.

Minimal investigation example (illustrative, not a finding):

```json
{
  "id": "example",
  "title": "A book",
  "sources": [{"id":"B1","title":"Book title","url":"https://example.org/book"}],
  "curiosity_atlas": {
    "entries": [{
      "id":"Q1",
      "question":"A recognizable curiosity",
      "answer":["A substantive answer"],
      "references":[{"source_id":"B1","section":"§2.3","printed_page_start":42,"level":"inspected"}]
    }]
  }
}
```

Only add fields when they do real work. Use optional families + family_id for meaningful grouping; term_ids for actual retrieval; applied_challenge:true and worked_solution (same block format as answer) for composed tacits. Answers may contain strings, {"heading":"..."}, {"code":"..."}. An ordinary question needs no technical nodes, bridges, classification, status or synthetic wrapper. An open question need not pretend to be answered.

Use `target_ids` when a question should reuse independently meaningful canonical nodes, which can themselves own references. The viewer follows direct targets without a bridge. Only use navigation_bridges for genuinely different conditional alternatives; never duplicate the same target or reference merely to render it. Source identity belongs in sources; a passage belongs on the question or mechanism that actually uses it. References use source_id, section/locator, printed_page_start or pages, and level (inspected or toc_only) where known. Keep edition, uncertainty, and printed-vs-PDF numbering clear. Performance models and worked examples are not experimental evidence.

## Preserve what matters

- Stable IDs, original valuable wording, meaningful alternatives, source anchors, notes and saved navigation. Keep knowledge canonical; derive presentations. Glossary vocabulary may grow without questions.
- Write answers at the resolution of the question; expose mechanisms and consequential variations. Preserve applied problems that naturally compose constituent machinery. No topic quotas or compulsory metadata. [Optional question types](QUESTION_TYPES.md) are diagnostic only.
- Technical studies, evidence records, larger scopes and source indexes are optional. Historical representations are supported for compatibility, not templates for new books. For mathematics, existing family-owned research and question_ids must remain scoped; use its REFERENCE_GUIDE.md. For manufacturing, preserve MFG-ISSUE IDs and source pagination distinctions. For robotics, distinguish fixed-wing from multirotor models. Use the appropriate book-specific guide for exact editions and limitations.
- The reader presents Questions, Tacits and Glossary, with direct content first and references at the article end. No compulsory graph traversal or synthetic sections.
- Test real curiosity-to-passage and source-to-curiosity routes, not merely JSON validity. Use [FKEN-16A](https://github.com/JadanPoll/Learning_Visualizations_Taxonomy/blob/main/Navigationals/Fractal_Knowledge_And_Ecosystem_Navigation.md#fken-16a--frustration-to-resource-traversability): try authentic frustrations without knowing the terminology and independently sample valuable source regions. A link is not evidence of applicability; successful navigation is not evidence of tacit competence.
- Keep the root guide short. Book-specific detail belongs with its book, method in the linked frameworks, viewer implementation in the viewer. No AI-facing prose in human-facing material.
