# Task

Re-read the exact existing talent rows after the Human checkpoint. The chat reply is only a trigger.

- Require one non-empty `talent_record_id` for each validated conclusion and reject duplicate ids.
- Read with pagination and require exactly one record for each Feishu record id. Never join by name.
- Accept only `录用`, `不录用`, or `待定` from `面试状态`; `已完成`, missing, or malformed rows block the complete conclusion run.
- Preserve the generated conclusion, Human decision, and Feishu record id.

```json
{
  "final_decisions": {
    "schema_version": "3.0",
    "status": "complete|blocked",
    "conclusion_run_id": "...",
    "confirmed": [{"candidate_id": "...", "candidate_name": "...", "decision": "录用|不录用|待定", "record_id": "...", "conclusion": {}}],
    "pending": [],
    "errors": []
  }
}
```
