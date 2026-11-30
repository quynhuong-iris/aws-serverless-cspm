---
title: "Worklog Week 7"
date: 2026-10-26
weight: 7
chapter: false
pre: " <b> 1.7. </b> "
---

### Objectives for Week 7:

- Finalize the overall system architecture for the **Event-Driven Serverless CSPM on AWS** using a 5-layer boundary model and a 9-step event flow.
- Scaffold the modular Python codebase for `Lambda: Rule Evaluator` (`CSPM-CONFIG-RULE-EVALUATOR`).

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Architect the 5-layer CSPM blueprint: `AWS Cloud`, `Region us-east-1`, `Monitoring & Logging`, `Security & Identity`, and `FinOps & Cost` <br> - Define synchronous (solid) vs. asynchronous (dashed) data flows across steps `1` through `9` | 26/10/2026 | 26/10/2026 | |
| Tue | - Inspect `invokingEvent` and `resultToken` payloads sent by AWS Config during Custom Rule invocations <br> - Design dynamic rule dispatching based on `configRuleName` inside `lambda_function.py` | 27/10/2026 | 27/10/2026 | <https://cloudjourney.awsstudygroup.com/> |
| Wed | - Design a unified tag-based exemption mechanism (`Exempt=true`) evaluated prior to compliance checks <br> - Plan four modular rule files inside the `rules/` package | 28/10/2026 | 28/10/2026 | |
| Thu | - **Hands-on:** <br>&emsp; + Initialize the `CSPM-CONFIG-RULE-EVALUATOR` directory structure with `lambda_function.py` and the `rules/` package <br>&emsp; + Implement the central handler and `config.put_evaluations()` reporting logic | 29/10/2026 | 29/10/2026 | |
| Fri | - **Hands-on:** <br>&emsp; + Package and deploy the initial evaluator function to AWS Lambda and link it to a Custom Config Rule <br>&emsp; + Verify `Execution Logs` streaming into Amazon CloudWatch Logs | 30/10/2026 | 30/10/2026 | |

### Achievements in Week 7:

- Finalized the complete serverless CSPM architecture clearly separating Regional services from Account-level Global governance.
- Built the extensible `CSPM-CONFIG-RULE-EVALUATOR` skeleton allowing new security checks to be added cleanly under `rules/`.
- Verified the bidirectional evaluation loop between AWS Config and Lambda (`4a: Invoke Custom Rules` and `4b: put_evaluations`).