# Design-skill intake — 2026-12-15

Real output from the three forwarded skill repositories, installed into Hermes on this box.

- `ui-ux-pro-max-2026-12-15/preview.html` — generated design-system preview (18,643 B); `design-system.txt` is 8,545 B and `validate_data.py` exited 0.
- `taste-skill-2026-12-15/design-plan.json` — dealt palette `white-signal-red`, hero `split`; raw `start.txt` (2,008 B) and `layout.txt` (2,120 B).
- `impeccable-2026-12-15.json` — daily scan of `forward-observer.html`: 1 finding (`wide-tracking`).
- `impeccable-verification.json` — 63 detector rule ids, plus measured verification scans: 116 findings on the workout guide and 41 on the CCNA guide.

Daily wiring: `tools/jobs/design_skill_daily.py` (`all` runs the suite), entries in `tools/toolbox_daily_use.py`, and the script-only cron `design-skills-daily.sh` at 05:45 UTC. Rotating outputs stay under `out/design-skills/YYYY-MM-DD/`; this directory is the durable intake evidence.
