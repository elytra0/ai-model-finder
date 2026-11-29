# Evaluation framework

## Task-fit checklist

| Category | What to test |
|---|---|
| Writing | Accuracy, tone, structure, editing, language quality |
| Coding | Correctness, tests, debugging, repository context, tool use |
| Reasoning | Multi-step accuracy, math, uncertainty handling |
| Research | Source quality, citations, browsing, freshness |
| Image | Prompt adherence, text rendering, editing, consistency |
| Video | Motion, temporal consistency, duration, control, audio |
| TTS | Naturalness, pronunciation, language/accent, latency |
| Speech-to-text | Word error rate, timestamps, diarization, language |
| Embeddings | Retrieval quality, multilingual behavior, dimensions |
| Local models | License, memory, VRAM/RAM, tokens/sec, setup |

## Suggested weighted score

Start with these weights and change them to match the user:
- Task quality/evidence: 35%
- Total cost/value: 25%
- Required features: 15%
- Speed/reliability: 10%
- Ease of access/integration: 10%
- Privacy/licensing: 5%

Rate each factor 1–5 only when evidence exists. A hard requirement failure disqualifies a candidate even if its weighted score is high.

## Fair comparison procedure

1. Use the same representative prompt/input for every candidate.
2. Use the same output constraints.
3. Run more than one test when results are stochastic.
4. Blind-review outputs when practical.
5. Score factual correctness, task completion, formatting, and editing effort.
6. Track price for the actual completed task, not just a headline token rate.
7. Save model IDs, dates, settings, and sources so the comparison can be repeated.

## Benchmark cautions

- Benchmarks measure different things and are not interchangeable.
- Leaderboards can lag behind model updates.
- Some scores are self-reported or based on narrow datasets.
- Human preference is not identical to factual accuracy.
- A model's benchmark score does not guarantee performance on a user's language, workflow, or domain.
