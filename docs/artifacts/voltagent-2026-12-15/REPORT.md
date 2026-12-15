# VoltAgent verification — 2026-12-15

- Repository: https://github.com/VoltAgent/voltagent
- Verdict: **consider** — a real TypeScript agent framework, not connected to our pipeline.
- GitHub snapshot: 11,161 stars, 1,245 forks, MIT, created 2025-04-16, last pushed 2026-12-07.
- npm adoption signal: `@voltagent/core` 51,653 downloads for 2026-12-08 through 2026-12-14.

## What it is

VoltAgent is an open-source TypeScript framework plus the VoltOps console. The code covers agents,
Zod-typed tools, MCP, memory/RAG, declarative workflows, supervisor/sub-agent patterns, voice,
guardrails, evals and resumable streaming. The example app defaults to `openai/gpt-4o-mini`, so the
LLM path needs a provider credential. VoltOps is a separate cloud or self-hosted operations surface.

## Real run on this box

- Runtime: Node `v26.12.1`; installed `@voltagent/core@2.11.1` and `zod@3.25.76`.
- Install: 336 packages in 10 seconds; no GPU required.
- Test: a two-step expense-approval workflow based on the repository README. This deliberately
  exercises the workflow runtime only, not an LLM call.
- Input: employee `EMP-123`, amount `250`, category `office-supplies`.
- Output: `status=completed`, business result `approved`, `approvedBy=system`, `finalAmount=250`.
- Usage: 0 prompt, 0 completion, 0 total tokens; workflow elapsed 11.71 ms; process wall 421 ms.
- Reproduce from `verify-run/`:

```bash
npm install --no-audit --no-fund @voltagent/core@2.11.1 zod@3.25.76
node workflow-smoke.mjs
```

The first unpatched smoke process left an open runtime handle and needed the harness timeout after
printing its result; the checked-in script exits explicitly and returned `rc=0`. No model quality,
VoltOps deployment, managed RAG, voice, or production reliability is claimed here.

## Fit

Keep as a TypeScript reference and a candidate if we build a standalone TS agent service. Our live
agent orchestration is Hermes plus Paperclip; adopting VoltAgent now would add a second runtime without
a shipping use case. No cron job: a framework is not a repeatable content job until one of our
workflows actually calls it.
