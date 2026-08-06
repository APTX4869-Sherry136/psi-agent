# Resume Approval Workflow

This bundle implements the first half of a two-run recruitment process:

    /workflow:resume-approval

It is intentionally a batch workflow, not a replacement for the lightweight
feishu-resume-review skill used to review one resume in a conversation.

## What it does

1. Load one explicit role configuration and the current scoring standards.
2. Copy supported attachments into a workspace-private, SHA-addressed inbox.
3. Extract standards and resumes in parallel.
4. Assess each readable resume and validate the complete batch deterministically.
5. Delete staged and extracted temporary copies on the successful path.
6. Create or reuse concise rows in the configured Feishu talent table.
7. Pause for Human initial review in that table.
8. Re-read decisions by exact Feishu record_id.
9. Create interview rows only for approved candidates.
10. Persist one sanitized private handoff per interview record_id, then finish.

The later interview-conclusion workflow starts from the returned
interview_record_ids. The two workflows are separate because interviews may
happen hours or days later; no workflow checkpoint needs to remain active between
them.

## Input

resume_files is an Artifact<List>. Each item may be a workspace-relative path,
an absolute workspace path, or a file inside the user's real Downloads/.psi
attachment directory:

    {
      "resume_files": [
        {"path": "incoming/example.pdf", "name": "example.pdf"}
      ]
    }

Supported formats are PDF, DOCX, Markdown, and plain text. Files are limited to
50 MiB. PDF text and OCR are delegated to read_pdf; DOCX extraction enforces
archive entry, uncompressed-size, and compression-ratio limits.

## Local configuration

The real deployment files are intentionally ignored by Git:

1. Copy resume-approval.defaults.inputs.example.json to
   resume-approval.defaults.json.
2. Copy role-requirements.inputs.example.json to role-requirements.json.
3. Replace every replace-me Feishu value.
4. Put scoring and interview standards under the configured standard_directory.

The committed role example is fully synthetic. Do not commit live Feishu
identifiers, real role plans, resumes, run artifacts, or files under .psi/.

## Why there are Program steps

Agent output is not trusted as a database contract. Small deterministic Programs
enforce source SHA coverage, configured role IDs, score totals and grades,
privacy rules, duplicate detection, and hard readiness gates before Feishu or
Human side effects. They also keep attachment path and cleanup behavior outside
prompts.

This is the necessary safety layer for a batch that writes external records. The
bundle deliberately omits optional dashboard generation, historical cohort
comparison, and final audit-document reporting.

## Runtime prerequisites

- the Workflow List/foreach contract from PR #1;
- workspace-relative PDF resolution for read_pdf;
- fail-closed singular Feishu record creation when no record_id is returned;
- configured Feishu credentials, tables, permissions, and matching visible fields.

## Validation

Repository tests live under tests/workflow/ and cover the compiler contract,
attachment boundaries, DOCX limits, strict configuration, assessment provenance,
privacy checks, grading, and private handoff idempotency.
