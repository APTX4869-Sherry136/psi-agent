# Interview Conclusion Workflow

This bundle implements the second half of the recruitment lifecycle:

    /workflow:interview-conclusion

It starts after interviews have been completed in Feishu. It does not resume the
earlier resume-approval run.

## Input

Pass one or more exact interview record IDs returned by resume-approval:

    {
      "interview_record_ids": [
        "recExample0001"
      ]
    }

## What it does

1. Validate unique record IDs and derive a deterministic conclusion run ID.
2. Read each completed interview row, its workspace-private assessment handoff,
   and its exact linked talent row in parallel.
3. Validate score evidence, weighted totals, downgrade rules, record coverage,
   candidate identity, and assessment preservation.
4. Generate one hiring recommendation per validated interview.
5. Validate hard-requirement evidence, formal decision matrix, risk coverage,
   remaining unknowns, privacy, and complete foreach coverage.
6. Prepare the existing talent rows for Human final review.
7. Pause while the Human writes 录用、不录用, or 待定 to each exact row.
8. Re-read those rows and return the confirmed decisions.

The workflow never creates a final decision itself. Missing decisive evidence
must result in hold, and Human decisions are authoritative only after they are
written to and re-read from Feishu.

## Dependencies

This bundle depends on resume-approval for the local defaults file, the private
handoff contract, and the shared zero-output readiness gate. The handoff directory
must remain in the same persistent workspace across both runs.

It also requires the Workflow List/foreach contract from PR #1 and the same
Feishu Base/table configuration used by resume-approval.

## Deliberate scope

Final audit-document generation and duplicate post-confirmation verification are
not part of this first version. The exact-row read performed after the Human
checkpoint is the final deterministic boundary, and its final_decisions artifact
is the workflow result.

Repository tests under tests/workflow/ cover compilation, separate Human
lifecycles, deterministic run IDs, interview score validation, evidence coverage,
risk closure, the decision matrix, and foreach identity coverage.
