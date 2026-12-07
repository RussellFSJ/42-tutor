---
name: 42-guided-debugging
description: Guide diagnosis of a compiler error, crash, leak, hang, or unexpected output.
---

Get the smallest failing input and actual and expected results. Attempt to reproduce the failure. If it does not reproduce or execution is unavailable, distinguish the reported symptom from observed evidence and choose the next observation needed to narrow it down. Pick one hypothesis and a discriminating observation, such as a debugger trace or Valgrind report. Ask the learner to interpret the evidence. After their revision, rerun the original failing check and a nearby regression case; report any checks that remain unverified.
