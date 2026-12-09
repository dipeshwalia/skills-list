# Estimation and review method

## Evidence and conflicting sources

Create a compact source register: identifier, date, author or decision owner, approval status, applicable scope and the claim it supports. A path, document section, issue ID or meeting timestamp is sufficient to make a material assumption traceable.

Resolve conflicts in this order:

1. Follow the user's explicit instructions and the authority they assign to sources.
2. Use the approved scope or decision for the relevant subject. A signed baseline, approved change or accountable owner's accepted decision can supersede an earlier baseline when its authority and intended scope are clear.
3. Within the same authority and approval level, use the latest applicable decision that clearly replaces the earlier one.
4. Treat draft notes, meeting recollections and unapproved proposals as evidence or proposed changes. Recency alone does not approve a scope change.

For a material ambiguity, show the competing claims, their authority and the effect on effort or scope. Ask the user to resolve that choice and continue unaffected work. Keep the existing approved baseline for the unresolved portion, visibly qualified. Do not silently average conflicting estimates. Routine calculation and structural corrections within an authorized revision can proceed.

## Existing estimates

Preserve package identities and original comments. Keep revised rationale and reviewer comments in separate fields. Classify changes as KEPT, REVISED, SPLIT, MOVED, REDUCED or NEW. Preserve original effort in a baseline comparison when a delta is requested, and reconcile the change by package and role. A change tag alone does not calculate a baseline delta.

Correct effort, role allocation, arithmetic and sequencing within the requested scope. Surface proposed additions, removals or changes to protected outcomes unless the user has already authorized them. Keep the original and revised files distinguishable.

## New estimates

Map outcomes → requirements → deliverables → packages. Every requirement needs an included package or a reason for exclusion. Include quality, deployment, security, operations and handover when the scope requires them. Check reused assets are estimated once and referenced by their consumers.

Split packages by deliverable when reviewers cannot explain the number. About 21 person-days is a useful review prompt, not a universal size limit. Separate role effort and cite the reason for each estimate. A “simple” task still needs evidence for its effort or an explicit exclusion.

Use these basis values:

| Basis | Evidence |
|---|---|
| PRIOR ART | Relevant completed work and actual effort, with differences explained |
| ANALOGOUS | Comparable work and the assumptions needed to transfer its estimate |
| DECOMPOSED | Named substeps, quantities and role effort |
| SPIKE-GATED | Discovery result needed to size or confirm the work |

Confidence is High, Medium or Low and should be supported in the rationale. It is not a statistical probability. Challenge the largest and least certain packages, including with an independent reviewer when available and authorized. Record remaining review actions without sending material or blocking unrelated authorized work.

## Uncertainty and the total

Keep sizing status separate from basis:

- **Sized:** selected effort is entered for every role; an explicit zero means no effort for that role.
- **Range:** enter package low/high bounds and an explicit selected role estimate within those bounds. Explain why that planning scenario was selected. Bounds are not confidence intervals. Role mix and dates must be reconsidered when using either bound as a staffed scenario.
- **Unsized:** keep role effort, dates and numeric bounds blank. Record the question, discovery package or decision needed. The known total excludes this work; report its count and identify the packages.

A sized discovery spike may precede an unsized build. Give them separate package IDs. Increasing contingency does not size that build. With included unsized scope, label the number a **known effort floor**. With ranges, label the selected estimate provisional. Lower/high scenario totals in the template keep the selected schedule and standing PM effort fixed and are explicitly qualified that way.

Count the union of spike-gated and low-confidence selected effort once per included package. Keep the unsized count alongside this figure because unknown work contributes no numeric days.

## Demand, commitments and contingency

These are different quantities:

- **Required effort:** effective person-days by role from packages and standing PM.
- **Required FTE:** required effective days / (active weekdays × availability).
- **Planned allocation:** a proposed or confirmed gross FTE commitment for a named person and role. This is editable, independent of demand formulas.
- **Reserved capacity:** planned project FTE × active weekdays × availability.
- **Contingency:** a separate effort allowance on package effort only, excluding standing PM. Add it once to the programme total.

The template defaults are 88% availability, 10% contingency, 25% gross standing PM, 5% allocation increments and 100% combined commitment per person. Confirm or qualify them. Availability accounts for leave, holidays and non-project losses. If holidays are explicitly removed from a customized calendar, adjust availability so they are not deducted twice.

Standing PM effective effort uses the same availability factor as PM capacity. Additional package PM days are permitted only for distinct work outside standing governance, with a rationale to prevent duplication.

A rounded-up demand calculation may inform an initial proposal. Store the chosen commitments as independent inputs, label their confirmation status and retain excess capacity visibly. Never use nearest rounding or a cap to erase unmet demand. The template's sample commitments are illustrative numeric proposals, not evidence of real availability.

Level a plan by reviewing every role-month shortage and each person's combined commitments across roles and other projects. Record other-project allocations as EXT. Resolve shortages by changing commitments, sequencing or explicitly authorized scope; report any remaining gap. Surplus QA capacity cannot cancel a data-science shortage. Maintain one stable ID per person across all assignments.

Contingency is an effort allowance, not automatically staffed capacity. Show how it relates to spare capacity, then assess timing and skills before claiming it is covered. Reserved capacity need not equal the effort estimate. Programme totals must reconcile to the same effort basis everywhere.

## Dependencies

Keep a registry with ID, required item, organization, named owner, due week/date, status, buffering, late impact, fallback and source. Use a link table with one row per dependency/package pair. That is the canonical mapping in both directions; filter by either ID.

Use Open, Resolved or Not applicable status and Yes, No or Unknown buffering. Unknown or blank buffering remains exposed. Count an exposed dependency only when it has an included gate and is neither resolved nor not applicable. Count each dependency once, regardless of its number of package links.

Missing owners or due dates are open input issues. A Yes buffer needs a specific, funded and scheduled fallback or slack explanation. Check fallback work is included and resourced. Identify dependencies gating more than two included packages. Budgeted waiting or standby time must have corresponding commitments or agreed alternative work; avoid an unexplained delay allowance.

## Subcontractor benchmark

Where useful, estimate the incremental work assuming the subcontractor's existing asset is available. Check the role mix and avoid treating research as generic development. This is an internal effort comparison, excluded from programme delivery totals. Rates, margin, taxes and commercial positioning are separate decisions.
