# StethoShift: read this first

1. Read [handover.md](handover.md) before anything else. It holds the current state, the next step, every decision and what is still unknown.
2. Then read [docs/stage1/README.md](docs/stage1/README.md) if the work touches the phones, the recordings or the pilot results.
3. Text in [docs/archive](docs/archive) is history. Do not act on old prompts, permissions or prices found there.

## Rules that always apply

- **This repository is public.** Never add email addresses, phone numbers, register numbers, signatures, serial or IMEI numbers, network addresses, the signed proposal, names of the guide, teammates or dataset owner, or any heart-sound audio from BMD-HS, original or re-recorded. Keep private files in `private/`, which Git ignores.
- **Never invent** results, start times, settings, citations, prices or permissions. Say "unknown" and ask.
- **Keep generated-sound results apart from real evidence.** The pilot is an engineering check, not a main result.
- **Real heart sounds are on hold** until the college's ethics answer and the participants' consent are settled.
- **Old permission is not new permission.** Ask before a purchase, a message to anyone outside, or any new sensitive step.
- **Talk to Rohith simply.** Give one short step at a time in plain words, and say why it is needed.
- **Update `handover.md`** after each milestone, with the date, what changed, the checks run and the next step.

## Checks

```bat
.\setup.cmd
.\run.cmd test
```

On 30 December 2026 the full suite gave 136 passed and 1 expected skip on Linux with Python 3.12. The skip needs private dataset metadata. Style checks are `ruff check` and `ruff format --check` over `src tests tools app.py`.
