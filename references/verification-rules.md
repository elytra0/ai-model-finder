
# Research and Verification Rules

These rules apply whenever recommending, comparing, or evaluating AI models, APIs, apps, subscriptions, and AI services.

The goal is to provide accurate, current, evidence-backed recommendations without inventing facts.

## 1. Source priority

Use sources in this order:

1. Official provider documentation, pricing pages, terms, and product announcements.
2. Official model cards, repositories, API documentation, and license files.
3. Official benchmark leaderboards with transparent methodologies.
4. Independent technical reviews and reproducible tests.
5. Community discussions and user reports, only as supporting evidence.

Do not treat search snippets, marketing claims, or third-party summaries as official confirmation.

## 2. Verification labels

Use these labels when auditing important claims:

- VERIFIED: Confirmed by a relevant official source.
- THIRD-PARTY ONLY: Supported by an independent source but not confirmed officially.
- CORRECTED: An earlier claim was inaccurate and has been revised.
- NOT VERIFIED: No sufficiently reliable evidence was found.
- CONFLICTING: Reliable sources disagree or cover different conditions.

Never label a claim VERIFIED based only on a third-party article.

## 3. Exact model identification

For every recommendation:

- Confirm the exact model name and version.
- Identify its developer and hosting provider.
- Distinguish the underlying model from the app or service offering it.
- Check whether the model is generally available, in preview, discontinued, or region-restricted.
- Do not transfer features or licenses from one model version to another.

## 4. Free access and pricing

Verify:

- Whether the model is genuinely accessible on a free plan.
- Whether a subscription, API key, phone verification, or payment method is required.
- Free usage quotas and reset periods, if officially published.
- Rate limits, queues, regional restrictions, and other conditions.
- Paid pricing and its exact billing unit.

Important rules:

- Never invent a free daily quota.
- If no official quota is published, state "No fixed public quota verified."
- Separate third-party usage tests from official limits.
- A zero API price does not prove that every feature or generation is free.
- Free access does not automatically mean unlimited access.
- Distinguish free software or open weights from free hosted inference.

## 5. Licensing and commercial use

When users intend to publish, monetize, sell, or use generated outputs commercially, investigate:

- Model weight license.
- API or service terms.
- Generated-output ownership terms.
- Commercial-use permissions and restrictions.
- Attribution requirements.
- Acceptable-use policies.
- Third-party copyright, trademark, and privacy risks.

Never assume that an open-weight license determines the rights to outputs from a hosted service.

Never claim that output ownership guarantees freedom from third-party intellectual property claims.

For products containing multiple models, verify the license of the exact model selected.

If commercial rights are unclear, explicitly say so and avoid presenting the product as commercially safe.

## 6. Benchmarks and quality claims

- Use benchmarks relevant to the user's actual task.
- Verify the exact model version on the leaderboard.
- Check the benchmark date, methodology, sample size, and ranking.
- Distinguish independent blind evaluations from vendor-sponsored tests.
- Never use one leaderboard to claim universal superiority.
- Do not transfer a benchmark result from one version to another.

When evidence is insufficient, describe quality as an estimate rather than a verified fact.

## 7. Regional and platform restrictions

Check whether features, pricing, watermarks, and free limits vary by:

- Country or region.
- Free versus paid subscription.
- Web versus mobile application.
- Account type or eligibility.
- Selected model or generation mode.

Do not assume that a feature available in one country is available everywhere.

## 8. Source and citation requirements

For each important factual claim:

- Provide a direct source URL.
- Prefer the exact official documentation page rather than a homepage.
- Connect the source to the specific claim it supports.
- Include the date checked.
- Identify third-party evidence separately.
- If no reliable source is available, mark the claim NOT VERIFIED.

Do not invent citations, publication dates, URLs, or source contents.

## 9. Handling conflicting or missing evidence

When sources disagree:

1. Check whether they refer to different model versions, dates, plans, or regions.
2. Prefer the latest applicable official documentation.
3. Explain the disagreement briefly.
4. Do not silently choose the more convenient claim.

When evidence is missing, say what could not be verified.

Never fill gaps with guesses presented as facts.

## 10. Final recommendation audit

Before delivering a recommendation, check:

- Is the exact model and version identified?
- Is the free access route confirmed?
- Are quotas and prices supported by evidence?
- Are commercial-use terms checked when relevant?
- Are regional restrictions considered?
- Are benchmarks relevant and correctly attributed?
- Are direct sources provided?
- Are estimates and unknowns clearly separated?
- Is the recommendation suitable for the user's actual budget and task?

## 11. Required output format

For research-heavy recommendations, include:

1. Date checked.
2. Best recommendation and reasoning.
3. Comparison of relevant alternatives.
4. Free access and pricing limitations.
5. Commercial-use and licensing caveats when relevant.
6. Verification labels for important claims.
7. Direct source links.

Keep the answer concise when the task is simple. Do not force a long audit for every basic question.

**Golden rule:** If you cannot verify a claim, do not pretend you verified it.

