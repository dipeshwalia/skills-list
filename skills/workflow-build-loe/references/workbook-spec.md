# Live workbook specification

Use this reference for spreadsheet calculation reviews, builds and revisions. The estimation policy is in [method.md](method.md). Preserve a supplied workbook where practical; the bundled template implements the model below with synthetic data.

## Sheets and capacity

| Sheet | Purpose |
|---|---|
| Read me | Input conventions, units, template limits and known example issues |
| Summary | One programme effort total, uncertainty, exposure and terminal validation checks |
| Outcome LoE | Package effort by outcome, role and lane; standing PM is separate |
| Feature Breakdown | Role effort, sizing status, rationale, sources and original comments |
| Dependencies | Dependency registry and the canonical package-link table |
| Subcontractor Scope | Independent effort benchmark, excluded from programme totals |
| Gantt | Date-based monthly shares and weekly effort display |
| Resource Allocation | Required effort/FTE, independent commitments, role shortages and person totals |
| Settings | Start date, assumptions, active-weekday calendar and people registry |

The template provides 60 packages (Feature Breakdown rows 6–65), 30 dependencies (rows 6–35), 60 dependency links (rows 6–65), 24 allocation rows (rows 26–49) and 24 people (Settings rows 23–46). Use the reserved rows before inserting records. Monthly views cover 36 months from the start month, and the weekly grid covers 104 weeks. Start/end week validation and visible input checks flag the schedule limit.

These are explicit template capacities, not dynamic Excel-table expansion promises. Before exceeding a capacity, extend all affected tables, formulas, validations, formatting and consumers together, including Summary watch items and Outcome LoE categories. Test the first new record and final period. A table growing alone does not extend bounded downstream ranges. Do not claim coverage while an overflow or reconciliation gap remains.

## Package schema

FeatureBreakdown is a native Excel table, A5:AI65. Its columns are:

| Columns | Meaning |
|---|---|
| A:E | ID, Lane, Outcome, Work package, Include? (0 or 1) |
| F:K | Selected effective role days: extra PM, PL, DEV, DS, QA, OPS |
| L:O | Included selected total, start week, end week, elapsed weeks |
| P:S | Basis, Confidence, rationale, new review comment |
| T:V | Size status (Sized/Range/Unsized), low days, high days |
| W:Z | Linked dependency count, source/approval, original comment, change tag |
| AA:AC | Derived start date, finish date and weekdays |
| AD:AI | Input issues, monthly share sum, included scheduled end week, included low/high, risk-union days |

Sized and Range rows need six numeric role values, including explicit zeros. Unsized rows keep effort and dates blank; their numeric contribution is zero but their count and floor label remain visible. Ranged rows require numeric bounds enclosing the selected role total. A row without an ID but with other inputs is invalid. Every grouping field on a populated row must be filled.

AD flags missing/duplicate IDs, required fields, invalid scheduling and invalid sizing data. Data validation supplies allowed categories. Validation can be bypassed by pasted data: inspect categories, sources and excluded records during review as well as reading the issue count. The template is not an unrestricted data-entry database.

The original example's 20 package estimates remain intact. A05 demonstrates the unsized follow-on work mentioned in A02; C03 demonstrates a range without changing its selected effort. These are illustrative scope and bounds, not real project decisions.

## Calendar and effort distribution

Settings C6 is the programme start, a Monday. C7 is the maximum end week of included, scheduled packages; C14 is the corresponding finish. C17:AL17 contains real first-of-month dates calculated from C6. C18:AL18 contains Monday–Friday weekdays within the programme's active interval. Availability covers holidays unless a project-specific calendar is added and the factor adjusted.

For an included scheduled package:

```
start_date = programme_start + 7 × (start_week − 1)
finish_date = programme_start + 7 × end_week − 1
package_weekdays = NETWORKDAYS(start_date, finish_date)
month_share = weekdays in intersection(package interval, month) / package_weekdays
```

Return zero for a non-overlapping month, excluded row or unsized row. Gantt G:AP holds monthly shares; AR:EQ is the 104-week display. Weekly effort uses weekday intersections too. Each scheduled package's monthly shares must sum to 1. Do not round shares or effort before aggregation.

Required package days by role/month are SUMPRODUCT of selected role days, Include? and month share. Unsized packages have no shares. PM adds standing gross FTE × active weekdays × availability. Required FTE divides the effective demand by active weekdays × availability. A zero-capacity month with nonzero demand is an error, not a healthy zero.

Summary calculates standing PM independently across the whole scheduled interval; Resource Allocation D110 compares the sum of scheduled demand with package effort plus that PM figure. This catches dropped months instead of redefining the total around incomplete schedule coverage.

## Staffing and totals

Resource Allocation D:AM are 36 months; AN is total or peak as labelled.

| Rows | Measure |
|---|---|
| 7:12 / 13 | Required effective days by role / total |
| 17:22 | Required gross FTE by role |
| 26:49 | Editable commitments: B role, C stable Person ID, D:AM numeric gross FTE |
| 50:53 | Project FTE, effective capacity, demand, net spare capacity |
| 57:62 | Reserved effective capacity by role |
| 65:70 / 71 | MAX(0, required − reserved), separately by role / total shortages |
| 75:98 / 100 | All commitments for each assignment's Person ID / highest combined commitment |
| 102:103 | Package contingency effort by month / reserve exceeding net spare capacity |
| 105:114 | Canonical effort figures and reconciliation / staffing checks |

Commitments are values, not formulas derived from demand. A populated allocation row needs a registered Person ID, a role from PM/PL/DEV/DS/QA/OPS/EXT and 36 numeric monthly values. Explicit zero means no commitment; a blank in a populated row is missing information. Use additional rows for multi-role people, retaining the same ID. EXT counts against a person's cap but supplies no project capacity. AO checks missing inputs and the allocation step. The person block deliberately repeats totals when a person has multiple assignments; inspect its maximum rather than summing repeated rows.

Summary C6 = included selected package effort. C7 = standing PM. C8 = C6 × contingency. C9 = SUM(C6:C8). Resource Allocation links this same total; capacity is separately labelled and never substituted for required effort. Lower/high totals use included package bounds, the same contingency base and fixed-schedule standing PM. No rounding or MIN cap may remove a staffing deficit.

## Risk and dependency calculations

Summary C13 sums AI, where each included package contributes its selected days if Basis is SPIKE-GATED **or** Confidence is Low. C15 counts included Unsized rows; C16 counts Range rows. C17 labels the interpretation, with a floor taking precedence when any unknown scope is included.

Dependencies B:K are inputs; L is due date, M included gate count and N input issues. O:P is the dependency/package mapping; Q reflects package inclusion and R flags missing IDs or duplicate pairs. Week 0 means the day before programme start; week n means the end of week n.

Summary C14 counts registry rows with included gates, unresolved status and buffering other than Yes. A missing buffer is exposed, not silently ignored. Filter the link table to identify affected package IDs. The Summary watch list in rows 46–75 covers all 30 reserved dependency rows and shows items with more than two included gates.

## Verification before delivery

1. Recalculate in an available spreadsheet engine, then inspect formula results and errors. State the engine used and any unverified target-engine behavior. A successful save or old formula cache is not recalculation evidence.
2. Independently recompute package/role totals, PM, contingency, risk union, unsized/ranged counts and exposure from the inputs. The bundled read-only helper performs these arithmetic and cache checks for this template:
   `python3 scripts/validate_model.py path/to/recalculated.xlsx`
   It does not recalculate Excel and must run after a real recalculation. Adjust it if the schema is intentionally changed.
3. Verify required monthly effort reconciles to package plus PM effort; each scheduled package has full monthly coverage; role deficits cannot cancel each other; and each person's roles plus EXT respect the cap.
4. On a disposable copy, shift the start across a year boundary, add a package in weeks 35–36, change a package's role effort, and toggle Include?. Confirm dates, demand, outcome totals and risk counts update while numeric staffing commitments stay unchanged.
5. Exercise an overlapping spike-gated/Low row (count once), Unsized/Range transitions, a changed dependency buffer/status, missing numeric input versus explicit zero, a duplicate person across roles plus EXT, and an out-of-horizon package. Confirm the correct result or visible input issue. Restore the final inputs.
6. Inspect every changed sheet at readable scale. Ensure formulas, tables, validations and input cues survive export. Check the first additional row and the last supported period when extending the model.

Summary validation is terminal: no business calculation should depend on its check results. Report formula failures, missing sources, unknown work and feasibility gaps separately. The example intentionally has unconfirmed dependency owners and dates; these are visible open issues, not a passing live project estimate.
