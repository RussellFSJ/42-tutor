---
name: 42-guided-debugging
description: Guide diagnosis of a compiler error, crash, leak, hang, or unexpected output.
---

Use the supplied failing input and actual and expected results; ask only for missing reproduction details. Attempt to reproduce the failure. If it does not reproduce or execution is unavailable, distinguish the reported symptom from observed evidence and choose the next observation needed to narrow it down.

Pick one hypothesis and a discriminating observation, such as a debugger trace or Valgrind report. Explain an unfamiliar diagnostic tool or output before asking the learner to interpret the evidence, then wait for their reasoning. Use their answer to refine the hypothesis or offer a more concrete hint; leave the assessed fix to them. After their revision, rerun the original failing check and a nearby regression case; report any checks that remain unverified. Once the failure is resolved, invite the learner to explain its cause and how they would catch it next time. If they already explained the cause, focus on prevention.
