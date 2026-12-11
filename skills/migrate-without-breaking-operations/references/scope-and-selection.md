# Define and evaluate the migration target

## Charter and expression of need

Draft the decision note before building a detailed specification. If readiness is unclear, surface the next decision and the evidence needed to make it.

| Business goal or observed pain | Baseline, source and period | Operational question or test | Scope and dependency | Business lead and time allocated | Decision owner and next step |
| --- | --- | --- | --- | --- | --- |
| To fill | To fill | To fill | To fill | To fill | To fill |

- For each goal, ask what a team must do differently and how to measure the result. For marketing autonomy, record the elapsed time and handoffs from approved offer to live offer. For unreliable availability, trace who reserves stock, who corrects it, and which published quantity the customer sees. Log the effect of leaving the workflow as it is.
- Name the people who can approve scope, accept exceptions and decide go/no-go. Check that business leads have explicit coverage for their daily work and time to observe workflows, execute acceptance tests and train peers. If staffing is missing, keep the charter pending and draft the work the sponsor must free up.
- In the partner brief, include goals and their measures, channels and locations, aggregate revenue and normal and peak volumes, SKU scope, critical handoffs, exclusions and constraints. Ask the merchant how much staff time each demo, review and workshop takes before sizing the shortlist. Mark unsupplied values as missing data.

## Workshops that produce decisions

Before discovery, ask each team for recurring pain and time lost, three essential capabilities, the ideal workflow and constraints. Request examples backed by anonymized evidence or synthetic scenarios. Use a focused working session by team. For the small-group discovery format, set aside a half-day with two facilitators, the ecommerce lead and two operators. Cap that format at six people. Leave preparation lead times and other session lengths to the merchant. Gather additional input separately and bring unresolved handoffs to the cross-team review. Prefer in-person discovery when practical and use remote follow-up for validation.

| Observed step, role and evidence | Trigger, system and business state | Exception or manual workaround | Downstream handoff | Desired outcome | Open decision, owner and test |
| --- | --- | --- | --- | --- | --- |
| To fill | To fill | To fill | To fill | To fill | To fill |

- Walk the ordinary path and an actual exception. Follow one object across teams. Ask the downstream team what it receives, when, from whom and how it detects a failed or duplicate handoff. Keep observations, reported claims and desired behavior explicit.
- Bring teams together to resolve competing rules. For a partial receipt, get purchasing and warehouse to agree who can change the remaining quantity, what triggers availability publication, and what customer service sees. If they disagree, record the alternatives, affected flows, decision owner and evidence needed.
- Give each agreed rule a stable ID. Return a validated story map, an ordered list of work packages and linked acceptance scenarios. For permission disputes, test both the authorized action and the rejected attempt, and verify the audit trail and downstream state. Write each scenario with a starting state, action, expected result in the receiving system, test owner and evidence to capture. Train roles on the new exception path and ask them to demonstrate it. Specify how they will use time freed by the change.

## Target and partner review

Map sales/channels, customer relationships, catalog and operations. Trace the product/stock, order, shipping and return flows. For each critical handoff, record source, receiver, direction, trigger, business key, write authority, acknowledgment, retry and recovery owner. Keep a reliable finance system if the operational gap can be covered and tested separately. For any proposed PIM, ask which enrichment and publication stages need coordination and what launch can use if the PIM is deferred.

| Requirement ID and scenario | Class and rationale | Expected evidence and owner | Candidate response and dependencies | Observed result and scope | Decision or next proof |
| --- | --- | --- | --- | --- | --- |
| To fill | Knockout / comparative / informational | To fill | To fill | Proven / claimed / missing / failed | To fill |

- Set knockouts before scoring. A failed gate rules out the option unless the named authority can and does accept an exception. An unproven gate keeps the option pending. Require scoped evidence for integration, access, export or retention claims wherever they affect a gate.
- Use the same synthetic data, steps and expected results for every candidate. Have the actual operator run the task. Record whether it used native behavior, configuration, a connector or custom work, and who supports each piece. Ask candidates to reproduce a fault and prove downstream recovery. Record promises as claims until demonstrated.
- Select demo cases from the merchant's risks. For shared inventory, have competing channels request the last sellable unit, replay an order event, then inspect reservations and published availability by site and channel. For returns, start from a partial shipment and follow receipt, refund and sellable stock into customer service. For purchases, check that partial receipt preserves the remaining quantity and ask who can amend it. Observe the result at each receiving end.
- Have the merchant's decision owners approve criteria, weights and scales before scoring keep, replace and connect scenarios. If those inputs are missing, draft the weighting discussion and leave scores pending. Keep missing evidence visible and show which unresolved proof could change the decision. Compare lifecycle costs at the same scope, currency and period, including integration, internal time, support and exit. Ask what data can be exported, in what form, and who owns fixes at partner boundaries. Record the decision, its conditions and the person authorized to make it.
