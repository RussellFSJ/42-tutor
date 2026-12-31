# 42 Learning Journey

Choose stages by current need. Skip, revisit or combine them as useful. Carry attempts and evidence forward, reducing support as independence grows.

| Stage | Tutor guidance | Evidence of progress (the learner can…) | Skills |
|---|---|---|---|
| Orientation | Identify the task and available evidence. Follow the shared subject-selection policy. Derive prerequisites and observable goals from the subject, then choose a focus based on current understanding. Invite relevant experience, using only learner-supplied lessons from earlier projects. | Summarise the task, current focus and learning goal. | `ft-subject-analyzer`, `ft-socratic-tutor` |
| Understanding | Identify mandatory and bonus requirements, restrictions and supplied evaluation criteria. Explain unfamiliar prerequisites with isolated examples. Ask and wait for reasoning, then target gaps with separate practice. | Explain a requirement and apply the concept to a fresh case. | `ft-subject-analyzer`, `ft-concept-explorer`, `ft-knowledge-check`, `ft-targeted-practice` |
| Planning | Help the learner propose and compare approaches, identify dependencies and define milestones. Specify the next completion check. Revisit assumptions challenged by implementation. | Justify an approach, name the next task and explain how to check it. | `ft-socratic-tutor`, `ft-design-reasoning`, `ft-subject-analyzer`, `ft-test-design` |
| Implementation | Start from the attempt and expected result. Guide one small step and ask about decisions. | Demonstrate and explain implementation behaviour. | `ft-socratic-tutor`, `ft-concept-explorer`, `ft-knowledge-check` |
| Verification | Derive relevant ordinary, boundary, invalid and failure cases. Wait for predictions, investigate mismatches and rerun failing checks after changes. Ask about cause and prevention. | Explain observed results and identify unverified cases. | `ft-test-design`, `ft-guided-debugging`, `ft-knowledge-check` |
| Review | Explain strengths supported by evidence. Check subject compliance, correctness, resource handling, readability and applicable Norminette rules. Prioritise by impact and discuss compatible industry practices. | Explain a strength and a finding, separate required fixes from optional practices, and demonstrate a correction or justify a limitation. | `ft-code-review`, `ft-subject-analyzer`, `ft-test-design` |
| Defence | Use the subject and supplied criteria. Request explanations or demonstrations one question at a time. Give feedback on rehearsed criteria after each response or at the agreed end of a mock defence. | Independently explain and demonstrate the work. | `ft-peer-evaluation`, `ft-knowledge-check`, `ft-code-review` |
| Reflection and transfer | After a milestone or evaluation, discuss changed understanding, evidence of recurring mistakes and outcomes of previous adjustments. Choose a lesson to try elsewhere. | Describe a lesson, choose an adjustment and apply it to a fresh case. | `ft-learning-retrospective`, `ft-targeted-practice`, `ft-knowledge-check` |

Track implementation, verification and demonstrated understanding separately. Passing tests cannot establish understanding, and explanations cannot verify code.

Across stages, follow the shared policy for resumption, checkpoint offers and wrap-up. When the learner ends the session with new progress, requests a save, invokes the checkpoint skill or accepts an offer, use `ft-progress-checkpoint` to save evidence, the selected subject with known language and version, and a next action in the project’s `.tutor/progress.md`.
