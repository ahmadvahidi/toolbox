# 100x quota gate — the real run behind the verdict

What this is: our upload gate (one short per channel per day, one long-form per channel per week,
nothing without a review verdict of `ok`) modelled for the checker that ships with
[100x-engineer-skill](https://github.com/DeadInternetStudios/100x-engineer-skill), plus the
artifacts that run produced on 2026-12-04.

## Reproduce

```bash
git clone --depth 1 https://github.com/DeadInternetStudios/100x-engineer-skill /tmp/100x
mkdir -p /tmp/gate/verify && cd /tmp/gate
cp /path/to/quota.mjs .
cp /path/to/verify/check.mjs verify/
node verify/check.mjs                              # exhaustive: 16 states, 32 transitions, all pass
node /tmp/100x/bin/100x.mjs init
node /tmp/100x/bin/100x.mjs verify add quota --kind postcondition \
  --property "After any accepted upload the counter of that kind and channel is exactly one, and no other counter moves; an upload without a review verdict of ok is refused" \
  --covers quota.mjs --command "node verify/check.mjs" --level exhaustive
node /tmp/100x/bin/100x.mjs verify run quota
node /tmp/100x/bin/100x.mjs verify mutate quota --file quota.mjs
```

## Numbers

| Step | Result |
|---|---|
| checker, first model | 16 states, 32 transitions, exhaustive, every check pass |
| `verify mutate`, first model | 50 defects planted, 40 caught (80 %) |
| gap the survivors named | the model never tried an unknown channel or kind |
| `verify mutate`, after adding the refusal probe | 50 planted, **44 caught (88 %)** |
| what is left | 2 error-message string edits (equivalent), 2 cases where a `TypeError` counts as the refusal |

Files: `verify/ledger.tsv` (one row per property, with a hash of the code it covers),
`verify/history.tsv` (every add/run/sync), `verify/mutation-quota.txt` (every planted defect and
whether it was caught), `verify/red-quota.txt` (the failing run that proves the check can fail).

The limit to remember: the checker ties the model to the real function and proves the model, but it
does not assert *which* error was thrown, so deleting a guard that throws still passes when the next
line throws a `TypeError`.
