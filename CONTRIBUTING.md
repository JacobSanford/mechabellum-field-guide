# Contributing

Thanks for helping. The dataset only stays useful if its claims are checked, so every change
needs a source.

## Correcting or adding a matchup

1. Edit or add an entry in `data/matchups/<answering-unit>.yaml`. Both units need a file in
   `data/units/`.
2. Write `why`, `favorable_when` and `weaker_when` in your own words. Keep each line short.
3. Add an `evidence` entry for every page you used, with the date you checked it. Add new pages
   to `data/sources.yaml` first.
4. Set `confidence` from the evidence: `high` needs two independent publishers that agree;
   one publisher gives `medium` at most.
5. Set `validated_through` to the live patch you checked against.
6. Run `just check` and `just build`, then look at the result in `site/`.

## Recording a patch

Follow "When a patch lands" in the README. A patch file records what changed; it never edits
claims. People review the records that `just stale` lists.

## Reporting a problem without editing YAML

Open an issue with the unit pair, what you saw, the patch, and a link or replay code if you
have one. Player reports count as observations; they help decide what to re-check, but they do
not raise a claim's confidence by themselves.

## Style

- Plain language for a player in their first weeks.
- Say what a unit does and when; skip absolute words like "always" or "hard counter" unless
  the mechanics guarantee it (for example, a ground-only unit can never hit air).
- Follow [docs/evidence-policy.md](docs/evidence-policy.md).
