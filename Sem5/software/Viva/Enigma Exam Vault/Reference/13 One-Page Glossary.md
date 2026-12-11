---
title: One-Page Glossary
tags: [enigma, viva, glossary, cram]
priority: 8
---

# One-Page Glossary

| Term | Meaning |
|---|---|
| **SRS** | Software Requirements Specification — what the system must do and its constraints |
| **P0/P1** | MVP-required / planned for v1 |
| **DFD** | Data Flow Diagram — what data moves between entities, processes and stores |
| **Balanced DFD** | Child inputs/outputs exactly match the parent bubble |
| **Data store** | Internal persistent data, e.g. D3 Submissions |
| **External entity** | Outside actor/system sending or receiving data |
| **Structure chart** | Modules, calls and data/control passed between them |
| **Transaction analysis** | Controller dispatches a request to one transaction module |
| **Transform analysis** | Input → central transform → output decomposition |
| **Cohesion** | How focused one module is; Enigma aims for high cohesion |
| **Coupling** | How dependent modules are; Enigma aims for low coupling |
| **Pure function** | Same inputs give same output; no external side effects |
| **Route** | Next workflow destination: verified, pending_peer, pending_admin |
| **Verdict** | Final accepted/rejected decision |
| **Quorum** | Minimum agreeing votes required; here 3 |
| **Cyclomatic complexity** | Independent-path count: E−N+2, P+1, or regions |
| **Basis path** | Linearly independent control-flow path |
| **EP** | Equivalence Partitioning: one representative per behaviour class |
| **BVA** | Boundary Value Analysis: below/on/above important limits |
| **Precision** | Of accepted AI results, how many are truly valid |
| **Recall** | Of valid evidence, how much the AI accepts |
| **Perceptual hash** | Image fingerprint used to find reused/duplicate media |
| **EXIF/GPS** | Media metadata stripped for privacy and anti-cheat |
| **JWT** | Signed session token carrying identity/role/expiry |
| **RBAC** | Role-Based Access Control |
| **Append-only** | Insert history; verdicts, votes and XP events are not edited |
| **p95** | 95th percentile; 95% of requests meet the stated response time |
| **RMMM** | Risk Mitigation, Monitoring and Management |
| **Liveness rule** | Posts/votes only during Live; Stories/Notes always open |
