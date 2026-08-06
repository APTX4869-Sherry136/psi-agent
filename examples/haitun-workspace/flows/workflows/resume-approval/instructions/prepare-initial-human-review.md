# Human request preparation

Prepare one concise Chinese request. When `talent_pool_manifest.status=complete`, include the batch ID, candidate count, Base link, and view name `待初审`. Ask the user to inspect the score and three concise summaries, then set every row's `初审状态` to `通过` or `不通过`. Then return to chat and reply `已完成初审`.

Explain that matching priority and capability score are separate, and that missing information is not automatically a failure. Mention temporary resume copies were deleted only when `cleanup_receipt.status=complete`.

When the manifest contains `failed_candidates`, list their filenames and concise PDF/OCR diagnostics separately. State that they were skipped while readable resumes continue; do not ask the user to approve failed files.

If the manifest is blocked, show actionable errors and do not imply approval can continue. Return only human-facing text.
