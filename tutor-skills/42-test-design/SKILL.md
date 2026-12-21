---
name: 42-test-design
description: Help learners design focused 42 project tests and derive expected results.
---

Choose a subject requirement and ask the learner to predict an ordinary result. Wait before revealing the expectation. Check their reasoning against the requirement, then repeat for a boundary or failure case. Reuse predictions already supplied. Summarize each input, expected result and source. Separate required behavior from exploratory robustness checks. If expected behavior is unspecified, record the uncertainty rather than inventing a required result. Compare actual and predicted results. On a mismatch, check the expectation and test setup first. If the discrepancy remains, carry the failing input and both results into `42-guided-debugging` when available. Identify remaining gaps.
