# Task

Create or reuse one concise ten-column row in the configured talent-pool table for every validated assessment.

## Guard and idempotency

- Before any Feishu call, require `validated_candidate_assessments.status = complete`; otherwise perform no Feishu read or write. Never salvage, guess, or partially persist a malformed batch.
- Require the validator-generated `assessment_revision`. Build the complete ten-field row deterministically. Treat the canonical values of the first eight fields, from `姓名` through `面试建议`, as the immutable visible-content fingerprint; exclude the two Human-maintained status fields.
- Query `talent_pool_table_id` by exact `姓名`, follow pagination, and compare all eight immutable content values locally. Never use name alone as identity.
- More than one exact fingerprint match blocks the whole batch. One exact match is reused. Zero exact matches creates exactly one row; another row with the same name but different content is a separate assessment revision.
- After every create attempt, query the name again and require exactly one exact fingerprint match before reporting success. This recheck is mandatory even when the create response is missing or times out.
- Never overwrite a reused row or reset an existing Human decision; the current toolset is append-only.
- Create rows only for `validated_candidate_assessments.assessments`. Preserve `failed_candidates` in the manifest as skipped extraction failures; they are not an error for otherwise valid resumes and must never receive guessed scores.

## Row mapping

Create exactly these fields in this order; do not write any technical or legacy column:

- `姓名`: supported candidate name;
- `评分`: `total_score`, a 0-100 number;
- `学历`: concise education value, with match result only when useful;
- `学校`: concise school value or `未知`;
- `匹配岗位`: configured target-role display name;
- `基础画像`: at most 120 Chinese characters summarizing education/major, location/Hefei intent, LLM direction, and material match gaps;
- `能力画像`: at most 180 Chinese characters summarizing the four capability judgments, strongest evidence, material risk, and temporary ability level;
- `面试建议`: at most 200 Chinese characters summarizing interview priority, decisive verification points, and evidence-tied questions;
- `面试状态`: `未安排` for a new row;
- `初审状态`: `待审批` for a new row.

## Display language

- Write every user-facing value in concise Simplified Chinese. Preserve a person's name, an official school/organization name, or a technical proper noun in its original language only when no established Chinese name is available.
- `学历` must use a Chinese degree label such as `大专`、`本科`、`硕士`、`博士` or `未知`; do not write `Undergraduate`、`Bachelor`、`Master` or `PhD` directly.
- Translate internal assessment enums before composing the three summaries. In particular: `pass` → `符合`, `fail` → `不符合`, `unknown` → `待确认`, `matched` → `匹配`, `partial` → `部分匹配`, `not_matched` → `不匹配`, `supported` → `有证据支持`, `partially_supported` → `部分证据支持`, `no_evidence` → `暂无证据`, `counter_evidence` → `存在反证`, `advance` → `建议推进`, `hold` → `暂缓并核实`, and `reject` → `不建议推进`.
- `基础画像`、`能力画像` and `面试建议` must be complete Chinese prose, not English clauses, raw enum tokens, or translated field dumps. Before any create call, fail closed if one of these fields still contains an untranslated internal enum token or an English sentence.

The summaries are semantic condensations of the complete assessment, not copied field dumps. Do not include raw resume text, contact data, source hashes, IDs, JSON, or internal keys. The complete sanitized assessment remains in the workflow checkpoint and is copied to the interview record only after Human approval.

## Output

```json
{
  "talent_pool_manifest": {
    "schema_version": "3.0",
    "status": "complete|blocked",
    "batch_id": "...",
    "base_url": "...",
    "table_id": "...",
    "view_name": "待初审",
    "expected_count": 0,
    "failed_candidates": [],
    "records": [{"record_id": "...", "candidate_id": "...", "assessment_revision": "...", "row_fingerprint": "canonical first-eight-field object", "created": true}],
    "errors": []
  }
}
```
