# AI Model Finder

An advanced, task-first Agent Skill that helps people choose AI models and services across text, coding, reasoning, image, video, audio, speech, embeddings, and multimodal workflows.

It researches current catalogues, pricing, free tiers, limits, benchmarks, licensing, and privacy—then recommends the best-fit free, budget, and premium choices.

## What it does

- Understands the user's task and constraints.
- Finds a short list of relevant models/services.
- Checks official pricing, quotas, modalities, and limitations.
- Uses task-relevant benchmarks instead of treating one leaderboard as universal.
- Distinguishes open weights from free hosted inference.
- Estimates usage costs when enough information is available.
- Recommends the cheapest option that meets the user's quality bar.

## Project structure

```text
ai-model-finder/
├── SKILL.md
├── README.md
├── LICENSE
├── CHANGELOG.md
├── scripts/
│   ├── fetch_openrouter_models.py
│   └── search_huggingface_models.py
├── references/
│   ├── research-sources.md
│   ├── evaluation-framework.md
│   └── cost-estimation.md
└── examples/
    └── example-requests.md
```

## Installation

This follows the open Agent Skills folder format. Support and installation paths vary by agent; check the host agent's current documentation.

### Claude Code

Copy the `ai-model-finder` folder into your project's `.claude/skills/` directory:

```text
your-project/
└── .claude/
    └── skills/
        └── ai-model-finder/
            └── SKILL.md
```

For a personal skill, Claude Code also supports a user-level skills directory. See the official Claude Code skills documentation for the current path and behavior.

### Other compatible agents

Use the host agent's documented skills directory and place the complete `ai-model-finder` folder there. The skill is designed around the portable `SKILL.md` convention; not every host implements every optional feature identically.

## Live catalogue helpers

The bundled scripts are optional. They use Python's standard library and do not need an API key.

### OpenRouter catalogue

```bash
python scripts/fetch_openrouter_models.py --query "vision" --limit 15
```

Examples:

```bash
python scripts/fetch_openrouter_models.py --free-only --limit 30
python scripts/fetch_openrouter_models.py --modality image --limit 20
python scripts/fetch_openrouter_models.py --query "coding" --sort pricing-low-to-high
```

This reads OpenRouter's public model catalogue. Prices are returned by the API and may change. The script displays per-million-token estimates only for token-priced text models; it does not attempt to convert every modality's pricing into a common unit.

### Hugging Face model discovery

```bash
python scripts/search_huggingface_models.py --query "text generation" --limit 20
python scripts/search_huggingface_models.py --task text-generation --limit 20
```

Hugging Face model discovery does not mean the model is hosted for free. Check each model card, license, hardware requirements, and inference provider.

## Live research requirements

For best results, use the skill in an agent that has web search or network access. The scripts provide catalogue data, but cannot independently assess quality, licensing, privacy, or real-world task fit. Always verify those details on official pages.

## Privacy and safety

- Never paste API keys or passwords into prompts or public repositories.
- Do not upload confidential data to a model/provider without checking its data policy.
- Check model and provider terms before commercial use.
- Treat benchmark scores as evidence, not guarantees.

## Contributing

Issues and pull requests are welcome. Please include official sources for pricing, capabilities, licensing, and quota changes.

## License

MIT. See [LICENSE](LICENSE).
