# Cost estimation guide

## First identify the billing unit

Common billing units:
- Input tokens and output tokens
- Images or image credits
- Generated video seconds or clips
- Audio minutes, seconds, or characters
- Requests or tasks
- Monthly subscriptions with quotas
- GPU time for hosted open-weight models

Do not compare different units without a workload assumption.

## Token API estimate

If rates are quoted per million tokens:

`estimated_cost = (input_tokens / 1,000,000 × input_rate) + (output_tokens / 1,000,000 × output_rate)`

If rates are quoted per token, remove the division by one million.

Account for cached input, batch rates, tool calls, image/audio tokens, minimum charges, and provider fees when applicable.

## Media estimate

Use the exact documented rate for the selected quality tier:
- Images: outputs × price per image
- Video: duration × price per second, if billed that way
- Speech: audio minutes or generated characters × rate
- GPU hosting: instance hourly price × runtime

Some services use credits rather than direct currency. Verify how many credits each operation consumes; do not assume one credit equals one generation.

## Subscription estimate

Check:
- Monthly/annual price
- Included quota
- Fair-use limits
- Model access restrictions
- Queue priority
- Overage charges
- Whether unused credits roll over
- Regional taxes and payment fees

## Report assumptions

Show the assumed workload and calculation. Label estimates clearly. If the user's usage is unknown, ask for volume or provide clearly labeled low/medium/high scenarios rather than pretending to know their bill.
