# Recruitment workflow design

## Boundary

Recruitment is split into two workflow runs:

- resume-approval owns ingestion, assessment, Human initial review, and
  interview-row creation;
- interview-conclusion starts later from exact interview record IDs and owns
  evidence validation and the final Human decision.

The Feishu interview table is the cross-day process surface. A workspace-private
handoff stores the sanitized assessment that is intentionally absent from the
visible ten-column talent table.

## Trust boundaries

The workflow treats three inputs differently:

- files are untrusted bytes and must stay within the workspace or the attachment
  directory before being copied into a SHA-addressed inbox;
- Agent output is untrusted structured data and must match every extracted resume
  SHA exactly once before the batch can continue;
- Human decisions are authoritative only after they are written to and re-read
  from the exact Feishu record captured before the checkpoint.

Names are never used as cross-step identity. Candidate identity is derived from
the staged file hash inside one run; cross-run identity uses Feishu record_id.

## Necessary complexity

Parallel extraction and assessment require explicit List artifacts and ordered
foreach collection. Deterministic Programs protect file boundaries, normalize
configuration, validate model output, and stop blocked batches before external
writes. The private handoff exists because the visible talent table intentionally
does not expose hashes, assessment revisions, or full structured evaluations.

Optional product features are excluded from this bundle: historical candidate
comparison, dashboard specifications, and final report-document generation.

## Failure behavior

- A confirmed PDF/OCR failure may be isolated as one minimal, privacy-checked
  failed candidate.
- Any undeclared source hash, malformed assessment, illegal score, duplicate,
  or privacy violation blocks the entire batch.
- Readiness gates produce no output and exit nonzero for blocked or empty input.
- Feishu rows are re-read after creation and joined by exact record ID.
- Private handoff writes are atomic and idempotent; conflicting existing content
  fails closed.

Temporary cleanup is currently an explicit successful-path step. A runtime-level
finally hook would be required to guarantee cleanup after every upstream failure;
until then, operators may remove abandoned files under the workspace-private
.psi/resume-approval/ directory.

## Data minimization

The talent table contains only user-facing summaries and Human statuses. The
private handoff excludes raw resume text and contact fields, and its assessment
must be byte-for-byte equivalent to the deterministic validator output carried by
the same workflow run.
