# Task

Prepare the existing ten-column talent rows for Human final review. Do not create or update any row.

- Require `validated_hiring_conclusions.status=complete`; otherwise perform no Feishu call.
- For every conclusion, use its exact `talent_record_id`. Read with pagination and require exactly one matching Feishu record id. Never join by name.
- Require `姓名` and `匹配岗位` to match the preserved assessment and `初审状态=通过`. Completion evidence comes from the exact linked interview row, so the talent row's current `面试状态` does not block final review.
- Include in the manifest a concise Chinese summary of recommendation, requirement evidence, hire reasons, risk closure, remaining unknowns, and confidence. This summary is shown by the Human checkpoint; it is not written into extra talent-pool columns.

```json
{
  "final_review_manifest": {
    "schema_version": "3.0",
    "status": "complete|blocked",
    "conclusion_run_id": "...",
    "base_url": "...",
    "table_id": "...",
    "view_name": "已结束",
    "expected_count": 0,
    "records": [{"record_id": "...", "candidate_id": "...", "candidate_name": "...", "interview_revision": "...", "recommendation_summary": "..."}],
    "errors": []
  }
}
```
