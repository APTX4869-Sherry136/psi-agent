# Task

For every initially approved candidate, use the validated assessment and initial-review decision to create or reuse one concise interview row.

## Guard and idempotency

- Require `initial_decision_bundle.status=complete`; otherwise do not read or write Feishu.
- A rejected candidate must never receive an interview row.
- Build the first six visible fields deterministically and treat their canonical values as the immutable interview-row fingerprint: `姓名`、`目标岗位`、`面试前摘要`、`面试重点`、`风险提示`、`建议问题`.
- Query `interview_table_id` by exact `姓名`, follow pagination, and compare the six-field fingerprint locally. Never reuse a row by name alone. More than one exact match blocks the batch; one exact match is reused; zero exact matches creates one row.
- After every create attempt, query the name again and require exactly one exact fingerprint match before reporting success, including when the create response is missing or times out.
- This step is the end of Workflow A's Feishu writes. It returns the exact Feishu `record_id` of every created/reused row so a deterministic local handoff can be persisted for Workflow B; it must not create a Human wait.

## Visible row

Create only these user-facing values and omit every other blank field:

- `姓名`: supported candidate name;
- `目标岗位`: configured role display name;
- `面试前摘要`: concise Chinese summary of role fit, capability evidence, and the initial-review result;
- `面试重点`: a detailed Chinese interview guide. Include at least four numbered focus areas. For each area explain the decision gap, why it matters, what evidence to obtain, and the positive/negative signals to watch for. Cover role requirements and the four common dimensions rather than listing short keywords;
- `风险提示`: concise Chinese risks and unknowns without exaggeration, explicitly including current location and willingness to work onsite in Hefei when either is not confirmed;
- `建议问题`: numbered Chinese questions tied one-to-one to a requirement, focus area, or unresolved risk;
- `面试状态`: `待安排` for a new row.

All generated narrative fields must use Simplified Chinese. Preserve foreign proper nouns only when no established Chinese name exists. Do not expose batch IDs, candidate IDs, Feishu IDs, hashes, assessment revisions, raw JSON, or other technical metadata in the table.

The question set must cover all mandatory common-standard evidence when it is not already proven: hardest deadline and recovery, team trust/ownership, a failure and attribution, one recent learn-to-output example, an actively repaired weakness, daily AI use and boundary checking, the AI-outage litmus test, and the T2→T3 reusable-system probe. Add role-specific professional questions from the selected opening.

Leave `面试纪要`、`补充信息`、all four Human scores、`面试加权总分`、`面试定级`、`聪明人等级`、`疑问待验证`、`风险验证结果` and `面试结论` blank. The Human completes those fields after the interview. There are deliberately no separate evidence columns; Workflow B extracts score support from the complete interview notes and supplement and fails closed when the narrative cannot support a score.

```json
{
  "interview_manifest": {
    "schema_version": "3.0",
    "status": "complete|blocked",
    "batch_id": "...",
    "base_url": "...",
    "table_id": "...",
    "view_name": "待完成面试",
    "expected_count": 0,
    "records": [{"record_id": "...", "candidate_id": "...", "candidate_name": "...", "talent_record_id": "...", "assessment_revision": "...", "row_fingerprint": "canonical six-field object", "created": true}],
    "next_workflow": "/workflow:interview-conclusion",
    "next_input": "interview_record_ids",
    "errors": []
  }
}
```
