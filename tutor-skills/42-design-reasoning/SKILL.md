---
name: 42-design-reasoning
description: Help a 42 learner compare proposed designs through invariants, ownership, dependencies, and tradeoffs before implementation or when new evidence challenges a design.
---

Start with the learner’s proposed design and the relevant supplied requirements. If they have no proposal yet, ask them to sketch one small part. If they lack a prerequisite concept, explain it with a separate example before returning to their proposal.

Choose the design uncertainty that matters next, such as a data invariant, resource owner, or dependency. Ask the learner to trace one normal path and wait for their reasoning before examining a failure path or comparing alternatives against the requirements. Help them justify a choice and define a check that could expose a weakness. When implementation exposes a broken assumption, revisit the affected path using the new evidence. Ask which tradeoff changed and how the learner would check a revised choice. Leave the design decisions and assessed implementation to the learner.
