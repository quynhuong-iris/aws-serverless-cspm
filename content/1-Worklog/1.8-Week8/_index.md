---
title: "Worklog Week 8"
date: 2026-11-02
weight: 8
chapter: false
pre: " <b> 1.8. </b> "
---

### Objectives for Week 8:

- Implement the first two custom compliance rules covering compute and network security: `check_ec2_required_tags.py` and `check_sg_open_ports.py`.
- Deploy and validate both rules in AWS Config (`check-ec2-tags` and `check-sg-ports`).

### Tasks to be carried out this week:

| Day | Task | Start Date | Completion Date | Reference Material |
| --- | --- | --- | --- | --- |
| Mon | - Inspect `AWS::EC2::Instance` `configurationItem` schemas (`tags`, `configurationItemStatus`) <br> - Implement `rules/check_ec2_required_tags.py` to enforce mandatory tags and safely handle deleted resources (`ResourceDeleted`) | 02/11/2026 | 02/11/2026 | |
| Tue | - Inspect `AWS::EC2::SecurityGroup` `configurationItem` schemas (`configuration.ipPermissions`, `fromPort`, `toPort`, `ipRanges`) <br> - Implement `rules/check_sg_open_ports.py` to detect sensitive ports (including wide port ranges) exposed to `0.0.0.0/0` | 03/11/2026 | 03/11/2026 | |
| Wed | - Integrate the `Exempt=true` tag bypass check across both `check_ec2_required_tags.py` and `check_sg_open_ports.py` <br> - Craft clear, actionable `Annotation` messages describing each violation | 04/11/2026 | 04/11/2026 | |
| Thu | - **Hands-on:** <br>&emsp; + Deploy the updated evaluator package to `Lambda: Rule Evaluator` <br>&emsp; + Configure Custom Config Rules `check-ec2-tags` and `check-sg-ports` in AWS Config with matching resource scopes | 05/11/2026 | 05/11/2026 | |
| Fri | - **Hands-on:** <br>&emsp; + Test missing tags on EC2 instances and open SSH port `22` (`0.0.0.0/0`) on Security Groups <br>&emsp; + Confirm accurate `COMPLIANT` and `NON_COMPLIANT` evaluations in AWS Config | 06/11/2026 | 06/11/2026 | |

### Achievements in Week 8:

- Implemented and deployed custom rules `check-ec2-tags` and `check-sg-ports` in production lab mode.
- Handled edge cases properly, including deleted resources (`NOT_APPLICABLE`), port-range overlaps, and `Exempt=true` tag exemptions.
- Produced descriptive `Annotation` outputs pinpointing missing tags or exposed ports and CIDRs.