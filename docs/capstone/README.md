# HR data warehouse modernization: capstone dossier

**Documentation baseline:** December 23, 2026. **Status:** proposed capstone-style framework for review; not a university-approved submission or a runtime validation.

Current: warehouse design artifacts and SQL schemas; a deployed warehouse is not demonstrated.

## Contents

1. [Proposal and problem statement](#proposal-and-problem-statement)
2. [Research and precedent](#research-and-precedent)
3. [Requirements and acceptance criteria](#requirements-and-acceptance-criteria)
4. [Architecture and system design](#architecture-and-system-design)
5. [Ethics, responsibility and sustainability](#ethics-responsibility-and-sustainability)
6. [Implementation and milestones](#implementation-and-milestones)
7. [Evaluation and evidence](#evaluation-and-evidence)
8. [Reflection and demonstration](#reflection-and-demonstration)

## Proposal and problem statement

Current: warehouse design artifacts and SQL schemas; a deployed warehouse is not demonstrated.

**Research question:** How can normalized personnel records become trustworthy dimensional metrics without exposing personal details?

**Objective:** Normalize source records; preserve keys and grain; derive auditable aggregate measures.

**Scope:** Document and evaluate existing artifacts or explicitly planned work. New functionality, deployments and academic submissions require a separate decision.

## Research and precedent

Use the repository artifacts below as primary project evidence. Distinguish design/learning notes from implemented code and test results. For the next research iteration, record author or organization, publication date, source, relevance, limitations and access date for each external source. Do not treat planned criteria or illustrative examples as measured evidence.

- [README.md](../../README.md)
- [DDS/README.md](../../DDS/README.md)
- [NDS/employee_ndm.md](../../NDS/employee_ndm.md)
- [DDS/f_headcount.sql](../../DDS/f_headcount.sql)
- [MDB/create_headcount_db_metastore_object.py](../../MDB/create_headcount_db_metastore_object.py)

## Requirements and acceptance criteria

- **CAP-01:** Document fact grain and foreign keys.
- **CAP-02:** Reconcile counts against normalized data.
- **CAP-03:** Expose only authorized aggregates.

These CAP labels are documentation-review criteria only, not replacements for existing requirement IDs. Keep a trace from each criterion to an artifact, test, or documented gap.

## Architecture and system design

The following is a conceptual evidence map for the project, not a claim of deployment. Components and transitions must be confirmed against the existing artifacts or marked as planned/historical.

```mermaid
flowchart TD
    N0["Source records"] --> N1["Normalized data model"]
    N1["Normalized data model"] --> N2["Dimensional facts and dimensions"]
    N2["Dimensional facts and dimensions"] --> N3["Aggregate analytics"]
    N3["Aggregate analytics"]
```

**Design decision:** prefer explicit boundaries and traceable inputs/outputs over introducing unnecessary new components; review alternatives against the research question, requirements, effort and risk.

## Ethics, responsibility and sustainability

Use synthetic employees; retain only required attributes and restrict identifying information. Preserve lineage and avoid unnecessary full refreshes.

Sustainability includes environmental impact (bounded resource use), social impact (equitable access, privacy and harm reduction), and institutional durability (maintainable code, traceable decisions and honest evidence). Review these dimensions alongside each requirement and keep a decision record when they conflict.

## Implementation and milestones

1. Map source fields to NDS.
2. Verify dimensional DDL.
3. Build a synthetic fixture.
4. Reconcile headcount at the declared grain.

**Illustrative code example** — original teaching snippet, not a claim that the repository uses this exact code. It has not been executed for this documentation change.

```sql
-- Illustrative: count fact rows at the documented grain, not unique people.
SELECT date_id, COUNT(*) AS active_fact_rows
FROM f_headcount
WHERE is_active = TRUE
GROUP BY date_id;
```

Use small reviewable changes with explicit tests; preserve the current implementation and applicable milestone and deployment restrictions.

## Evaluation and evidence

**Proposed acceptance targets / checks** (not test results): Zero duplicate grain keys; zero orphaned dimension keys; exact reconciliation on a small synthetic fixture; record exceptions and runtime.

| Evidence to record | Current dossier status |
| --- | --- |
| Existing source baseline | Linked in research section |
| Test run, command, environment and commit | Not executed in this documentation pass |
| Measured results and exceptions | Pending an approved evaluation |
| Independent walkthrough and limitations | Pending review |

Record expected versus observed outcomes, test fixtures, date, and unresolved issues. Do not promote an unverified target to a verified result.

## Reflection and demonstration

Demonstrate one date's lineage from source to aggregate; distinguish row counts from employee counts.

After evaluation, record: what worked; what did not; which design choice changed and why; how ethical and sustainability constraints affected the result; what evidence supports the conclusion; and the next decision. A capstone is complete only when its claims and limitations can be independently explained.
