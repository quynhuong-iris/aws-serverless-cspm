---
title: "AWS Cost Optimization: Automating EBS Snapshot Lifecycles with AWS DLM"
date: 2026-11-30
weight: 3
chapter: false
pre: " <b> 3.3. </b> "
---

# AWS COST OPTIMIZATION: AUTOMATING EBS SNAPSHOT LIFECYCLES WITH AWS DLM

Alongside EC2 compute charges, Amazon EBS Snapshot storage is one of the most common sources of silent cost bloat in monthly AWS bills. Without automated governance, daily snapshots accumulate indefinitely, and orphaned snapshots left behind after terminating EC2 instances or deleting EBS volumes continue incurring recurring storage fees. **Amazon Data Lifecycle Manager (DLM)** solves this at no additional service cost by automating the creation, retention, and deletion of EBS snapshots.

Key points to know:

- **Eliminates silent storage waste:** Prevents unbounded accumulation of outdated daily backups and orphaned snapshots from deleted resources.
- **Step 1 — Tag target EBS volumes:** Apply a consistent tagging strategy (for example, `Backup: Daily`) to identify volumes that require scheduled backups.
- **Step 2 — Configure a DLM Lifecycle Policy:** In **EC2 Console → Elastic Block Store → Lifecycle Manager**, target the assigned tags, define a backup schedule (e.g., daily at 00:00), and enforce a retention rule (such as retaining only the latest `7` snapshots or `7` days) for automatic cleanup.
- **Step 3 — Optimize long-term storage with Archive Tier:** For compliance data requiring `6`–`12` months of retention, configure a lifecycle rule to automatically transition snapshots to **EBS Snapshots Archive** after `30` days to reduce storage costs compared to the Standard tier.

With a one-time setup taking roughly 15–30 minutes, teams can enforce a reliable "automated backup, automated cleanup" workflow that keeps monthly AWS storage costs predictable.

- **Original Post:** [AWS Study Group - Tối ưu chi phí AWS: Đừng để EBS Snapshot "đốt tiền" âm thầm](https://www.facebook.com/photo/?fbid=2585541341942536&set=gm.2354693815295577&idorvanity=660548818043427)
- **Screenshot:** ![AWS Cost Optimization - EBS Snapshot DLM](https://quynhuong-iris.github.io/aws-serverless-cspm/images/Blog_3.png)
