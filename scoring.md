---
layout: default
title: Scoring System
---

# Scoring System

Fixed rules decide the clear cases. For the rest, an AI model answers five yes/no questions and
fixed code (`src/selection.py`) turns the answers into a score.

## Pipeline

1. **Rules** (`filtering.rules`) — `must` items are always in the briefing: they skip the AI's judgement and the limits, and the AI cannot drop them as duplicates of another story. `also` items appear only as links under "Also released".
2. **Content preparation** — HTML tags and link addresses are removed. The AI reads the first 6000 characters, plus later lines that mention security, breaking changes or removals.
3. **Checklist** — The AI answers the questions below. A missing or unclear answer is asked again, up to 3 times; then the item scores 0.
4. **Grouping** — `ai.analysis_group_size` items share one request (default 1). An item without a clear answer is asked again on its own.
5. **Decision** — Items scoring at least `filtering.ai_score_threshold` pass.

## Checklist

| Question | Points |
|----------|--------|
| `on_topic`: about the reader's topics? | no: the score is 1 and nothing else counts; yes: 5 |
| `routine`: only small fixes or promotion? | yes, and no action needed: the score is 3 |
| `needs_action`: must a user do something? | +3 |
| `new_capability`: something new to do or choose? | +2 |
| `useful_practice`: a lesson the reader can apply? | +1 |

With a threshold of 6, an on-topic item needs one more yes. The reader's topics are in
`CONTENT_ANALYSIS_SYSTEM` (`src/ai/prompts.py`).

## Saved decisions

Each run writes `data/decisions/<date>.json`: for every item the decision, the rule or answers
behind it, and the text it was based on. In GitHub Actions it is the run's `decisions` file, kept
for 90 days.

The daily workflow restores the last run's file as `data/previous_decisions.json`. A story the AI
rejected then is not judged again, unless its text or the questions changed or its points doubled.

## Half-price batches

With `ai.batch_wait_minutes` above 0, the Anthropic client sends requests through the Message
Batches API at half the price. One run waits at most that long in total, then asks directly. The
log shows each batch's waiting time and the tokens at each price.

## Filtering

After scoring, items are filtered by `filtering.ai_score_threshold` (default: `7.0`) and sorted by score descending. Optional balanced digest quotas are then applied before enrichment.

```json
{
  "filtering": {
    "ai_score_threshold": 7.0,
    "time_window_hours": 24,
    "max_items": 20,
    "category_groups": {
      "ai": {
        "limit": 5,
        "categories": ["ai-news", "ai-tools", "machine-learning"]
      }
    }
  }
}
```

`category_groups` limits each configured category group independently.
`max_items` caps the merged result. Both fields are optional; without them,
scoring and filtering behave as before.

`skip_published_days` (default: `0`, off) drops items whose URL was already published in a
briefing in `docs/_posts` during the last N days, so the time window can be longer than the
interval between runs without repeating news.

## Enrichment

Items that pass the score threshold and any balanced digest limits go through a second AI pass for enrichment (`src/ai/enricher.py`):

1. **Concept extraction** — AI identifies 1-3 technical concepts in the item that may need explanation.
2. **Web search** — Each concept is searched via DuckDuckGo to gather grounding context.
3. **Structured analysis** — The item content and search results are sent to AI, which produces:
   - `whats_new` — what specifically happened or changed
   - `why_it_matters` — significance and impact
   - `key_details` — notable technical details or caveats
   - `background` — background knowledge for readers without deep domain expertise

These fields are combined into a `detailed_summary` stored in the item's metadata and used in the final daily summary.
