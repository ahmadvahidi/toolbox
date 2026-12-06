# What actually runs every day on this box — filed 2026-12-06

Snapshot of the Hermes cron fleet: **58 jobs, 55 enabled**. Listed by time (UTC) so the shape of a day is
visible. Everything not marked `script` is an LLM-driven job; `script` jobs are plain shell/Python with no
model in the loop, which is what you want for anything that must be deterministic.

## Always on

| cadence | job | what it guards |
|---|---|---|
| 1 min | WhatsApp chat | inbound message pump |
| 5 min | WhatsApp watchdog, openGym watchdog | liveness of both services |
| 10 min | gateway watchdog, atomic keepalive | the agent gateway and the knowledge server |
| 15 min | kilo-bridge keepalive | bridge process |
| 30 min | DE VPN watchdog, hindsight memory watchdog | VPN endpoint reachability, memory store |
| 6 h | atomic knowledge ingest | index new documents |
| 00:20 / 04:20 / 08:20 | retry blocked uploads | anything the publish gate refused, re-tried |

## Morning (03:00–09:00)

- 03:00 nightly self-check of *all* automations (script) — reports failing jobs, disabled-but-expected jobs,
  and delivery failures as one message.
- 05:00 content brief, 05:10 toolbox refresh, 05:20 team work orders, 05:20 case-file snapshot,
  05:30 channel brief (Paperclip), 05:40 toolbox backlog intake (10 repos/day).
- 07:00 team daily report.
- 09:00 tech short; Tue/Fri 09:00 case-file production (unlisted).

## Midday (10:00–14:30)

- 10:00 repo short lane (Wed/Sat), 11:00 Instagram carousel, 12:00 German long-form (Tue),
  12:30 comment auto-reply, 12:40 daily ideas, 12:45 review + publish pass.
- 13:00 daily short, 13:30 "use one tool for real" pass (script + artifact required).

## Evening (16:00–21:30)

- 16:00 class reminders; 17:00 daily short (second channel); 18:00 growth report (Sun) and upgrade queue
  (06:00 + 18:00).
- 19:00 no-repeat guardian (topic dedupe before anything renders), 20:00 subscriber milestone,
  20:30 full backup (secrets, encrypted), 20:40 Instagram duplicate audit, 21:00 daily backup,
  21:30 Instagram mirror.
- Weekly: Fri 11:00 English long-form, Mon 07:00 retention, Mon 08:00 visual coverage, Mon/Thu 08:00
  growth verdict, Mon 06:40 virality scout, Mon 10:00 repo watch, Sun 18:00 weekly growth report.

## Lessons this fleet taught

1. **Script jobs for anything with a gate.** The publish pipelines are scripts calling a review gate; the
   LLM jobs only produce content. A model in the publishing path means a model can invent metadata.
2. **A watchdog per external dependency, not per service.** Gateway, WhatsApp, VPN, memory and bridge each
   have their own, because they fail independently and one dead dependency looks like "the agent is dumb".
3. **Self-check must assert intent, not just exit codes.** The useful part of the 03:00 job is the list of
   jobs that *should* be enabled and aren't, and jobs whose last delivery failed.
4. **Unpushed work is not backed up.** Every generated artifact that matters has a push or a backup step in
   the same job, otherwise the day's work exists on one disk.
