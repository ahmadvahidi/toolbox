import { createWorkflowChain } from "@voltagent/core";
import { readFileSync, writeFileSync } from "node:fs";
import { performance } from "node:perf_hooks";
import { z } from "zod";

const workflow = createWorkflowChain({
  id: "expense-approval-smoke",
  name: "Expense approval smoke test",
  purpose: "Verify the open-source workflow runtime without an LLM key",
  input: z.object({
    employeeId: z.string(),
    amount: z.number(),
    category: z.string(),
    description: z.string(),
  }),
  result: z.object({
    status: z.enum(["approved", "rejected"]),
    approvedBy: z.string(),
    finalAmount: z.number(),
  }),
})
  .andThen({
    id: "check-approval-needed",
    resumeSchema: z.object({
      approved: z.boolean(),
      managerId: z.string(),
      adjustedAmount: z.number().optional(),
    }),
    execute: async ({ data, suspend, resumeData }) => {
      if (resumeData) {
        return {
          ...data,
          approved: resumeData.approved,
          approvedBy: resumeData.managerId,
          finalAmount: resumeData.adjustedAmount ?? data.amount,
        };
      }
      if (data.amount > 500) {
        await suspend("Manager approval required", {
          employeeId: data.employeeId,
          requestedAmount: data.amount,
        });
      }
      return {
        ...data,
        approved: true,
        approvedBy: "system",
        finalAmount: data.amount,
      };
    },
  })
  .andThen({
    id: "process-decision",
    execute: async ({ data }) => ({
      status: data.approved ? "approved" : "rejected",
      approvedBy: data.approvedBy,
      finalAmount: data.finalAmount,
    }),
  });

const input = {
  employeeId: "EMP-123",
  amount: 250,
  category: "office-supplies",
  description: "New laptop mouse and keyboard",
};
const started = performance.now();
const run = await workflow.run(input);
const elapsedMs = Math.round((performance.now() - started) * 100) / 100;
if (run.status !== "completed") throw new Error(`Workflow failed: ${JSON.stringify(run.error)}`);
if (run.result?.status !== "approved" || run.result?.finalAmount !== 250) {
  throw new Error(`Unexpected result: ${JSON.stringify(run.result)}`);
}
const evidence = {
  repo: "VoltAgent/voltagent",
  package: "@voltagent/core",
  packageVersion: JSON.parse(readFileSync("node_modules/@voltagent/core/package.json", "utf8")).version,
  node: process.version,
  date: new Date().toISOString(),
  input,
  status: run.status,
  result: run.result,
  usage: run.usage,
  elapsedMs,
  llmKeyRequired: false,
};
writeFileSync("workflow-run.json", JSON.stringify(evidence, null, 2) + "\n");
console.log(JSON.stringify(evidence, null, 2));
process.exit(0);
