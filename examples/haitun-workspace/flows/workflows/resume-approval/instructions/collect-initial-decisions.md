# Task

Re-read the talent-pool table after the Human checkpoint and join decisions to the validated assessments. The chat reply is only a trigger.

- Require `talent_pool_manifest.status=complete` and join each assessment to the exact Feishu `record_id` stored in that manifest. Never join by name.
- Re-read the table with pagination and require exactly one record for every stored `record_id`.
- Accept only `通过` or `不通过` from `初审状态`; `待审批`, missing, or malformed rows block the whole batch.
- Preserve the complete assessment, `record_id`, and status. The chat response is never treated as a decision.

```json
{
  "initial_decision_bundle": {
    "schema_version": "3.0",
    "status": "complete|blocked",
    "batch_id": "...",
    "approved": [{"assessment": {}, "record_id": "...", "initial_status": "通过"}],
    "rejected": [],
    "pending": [],
    "errors": []
  }
}
```
