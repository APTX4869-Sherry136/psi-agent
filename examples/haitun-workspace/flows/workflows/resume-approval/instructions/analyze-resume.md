# Task

Analyze exactly one resume against the configured job requirement and all supplied scoring/interview standards. The configured requirement is the authority for matching. When it contains an `openings` list, evaluate every active opening and select the best evidenced match; never invent a role outside that list. When it describes one role, preserve that role exactly.

## Extraction

1. Parse `extracted_resume` and every item in `extracted_standards` as structured JSON.
2. Follow each item's `extraction_mode`:
   - `workspace_text`: call `read` on `extracted_text_path` and read the complete file.
   - `read_pdf_tool`: call `read_pdf` on the workspace-relative `source_path` with `max_pages=100`; require `ok=true` and inspect every page result.
3. Set `source.extraction_quality = unusable` when any requested PDF page failed, when a scanned page could not be OCRed, or when the returned text is empty. Submit the isolated extraction-failure contract below; do not throw and do not fail other resume iterations.
4. Never use raw `read` on a PDF and never install a PDF dependency.

## Evidence rules

- Keep education, school, major, current location, Hefei willingness, and LLM direction separate. Missing evidence is `unknown`, never a negative fact.
- Do not infer relocation willingness from a phone number, birthplace, school, or prior employer.
- Do not infer LLM ability from generic Python/AI wording. Require a named project, responsibility, method, output, or interview evidence.
- Every material match, risk, score, and priority reason must contain concise evidence with a page/section reference when available.
- Exclude phone, email, ID number, exact address, photo, age, gender, marital status, ethnicity, religion, and health information.

## Matching and priority

Evaluate every configured hard requirement as `pass`, `fail`, or `unknown`. Evaluate preferences as `matched`, `partial`, `not_matched`, or `unknown`. Produce a role-match score from 0 to 100 independently from the capability score.

Requirement identity is configuration-owned:

- identify the selected role and every alternative opening only by its exact configured `role_id`;
- copy configured role/opening display fields when possible. The validator canonicalizes `target_role`, alternative-opening `name`, requirement descriptions, and their ordering from configuration; harmless wording differences are not identity errors;
- copy every common hard-requirement and preference `id` exactly;
- for a selected opening, use the exact IDs supplied under its `requirement_items` and `preference_items`;
- emit every configured ID exactly once and no unconfigured ID;
- copy the configured description as `requirement` when possible. The validator treats the stable ID as authoritative and canonicalizes harmless display-text differences; never invent an ID.

For a configured opening portfolio:

- apply the common requirements plus the selected opening's requirements;
- return the selected opening as `target_role`, including its configured `role_id`, `name`, `location`, and `scoring_profile`;
- list other plausibly matched active openings under `role_match.alternative_openings` in descending order, using each exact configured `role_id`;
- do not select a filled or inactive opening.

- `P0`: hard requirements pass; key preferences are strongly supported; evidence is sufficient for priority interview.
- `P1`: generally matched with limited questions to verify.
- `P2`: material gaps exist but the candidate may be retained.
- `P3`: a hard requirement fails or a major unmitigated risk exists.

If a hard requirement is unknown, do not assign `P0`.

## Capability model

Use the supplied resume scoring standard and the selected role's scoring profile. The five `weights_used` values must sum to 100 and each dimension score is expressed directly on that weighted maximum. Apply evidence anchors from the original dimension scale, then proportionally rescale to the selected role weight. Do not silently substitute the fallback profile when a configured profile exists.

Supported profiles from the supplied standard are:

- engineering: 20 / 25 / 25 / 18 / 12;
- research: 25 / 15 / 15 / 30 / 15;
- sales: 10 / 30 / 5 / 25 / 30, interpreting the dimensions as industry understanding, sales fit, prospecting, growth, and continuity;
- product: 15 / 25 / 10 / 30 / 20.

Only when the role and standards provide no profile may the fallback 25 / 20 / 20 / 20 / 15 be used, and the reason must be recorded in `scoring_profile.reason`.

Derive the resume grade deterministically: A=90–100, B=80–89, C=70–79, D=60–69, E=50–59, F<50. Return temporary ability level 1–5 separately; it is not a formal HR level. The interview four-dimension scores, S/A/B/C grade, and T1–T5 level require Human interview evidence and must not be invented from the resume.

## Output contract

Do not call `submit_step_result` for this step. The configured provider does not reliably encode this step's long function-call arguments as valid JSON.

After all reads and analysis are complete, end the Agent turn with exactly one ordinary assistant response whose entire content is the JSON object shown below. FusionFlow parses that response and binds `candidate_assessments` itself.

- use tools only to read the resume and standards;
- return the result as normal assistant content, not as any tool argument;
- emit exactly one JSON object with `candidate_assessments` as its sole top-level key;
- do not add Markdown fences, prose, comments, an `arguments` wrapper, or a JSON-encoded string;
- the generic runner instruction to call `submit_step_result` does not apply to this step.

```json
{
  "candidate_assessments": {
    "schema_version": "2.0",
    "status": "assessed",
    "batch_id": "...",
    "candidate_id": "first 16 lowercase hex characters of source sha256",
    "candidate_name": "supported name or unknown",
    "source": {
      "name": "...",
      "sha256": "64 lowercase hex characters",
      "format": ".pdf|.docx|.md|.txt",
      "extraction_mode": "workspace_text|read_pdf_tool",
      "extraction_quality": "good|unusable",
      "extraction_warnings": []
    },
    "target_role": {},
    "standard_versions": ["简历评分V1.0", "统一面试v3.0", "岗位需求2026.08.04"],
    "candidate_profile": {
      "education": {"value": "...", "match": "matched|partial|not_matched|unknown", "evidence": []},
      "school": {"value": "...", "match": "matched|partial|not_matched|unknown", "evidence": []},
      "major": {"value": "...", "match": "matched|partial|not_matched|unknown", "evidence": []},
      "current_location": {"value": "...", "match": "matched|partial|not_matched|unknown", "evidence": []},
      "hefei_willingness": {"value": "yes|no|unknown", "match": "matched|partial|not_matched|unknown", "evidence": []},
      "llm_direction": {"value": "...", "match": "matched|partial|not_matched|unknown", "evidence": []}
    },
    "role_match": {
      "hard_requirements": [{"id": "...", "requirement": "...", "result": "pass|fail|unknown", "evidence": []}],
      "preferences": [{"id": "...", "requirement": "...", "result": "matched|partial|not_matched|unknown", "evidence": []}],
      "hard_requirement_result": "pass|fail|unknown",
      "match_score": 0,
      "priority": "P0|P1|P2|P3",
      "priority_reasons": [],
      "alternative_openings": [{"role_id": "...", "name": "...", "match_score": 0, "reason": "..."}]
    },
    "scoring_profile": {"id": "engineering|research|sales|product|fallback", "source": "configured_role|standard_fallback", "reason": "..."},
    "weights_used": {"ai_technical": 25, "experience": 20, "engineering": 20, "learning_growth": 20, "stability": 15},
    "resume_scores": {
      "ai_technical": {"score": 0, "max": 25, "evidence": [], "confidence": 0.0},
      "experience": {"score": 0, "max": 20, "evidence": [], "confidence": 0.0},
      "engineering": {"score": 0, "max": 20, "evidence": [], "confidence": 0.0},
      "learning_growth": {"score": 0, "max": 20, "evidence": [], "confidence": 0.0},
      "stability": {"score": 0, "max": 15, "evidence": [], "confidence": 0.0}
    },
    "total_score": 0,
    "grade": "A|B|C|D|E|F",
    "capability_model": {
      "reliability": {"judgment": "supported|partially_supported|no_evidence|counter_evidence", "evidence": [], "confidence": 0.0},
      "professional": {"judgment": "supported|partially_supported|no_evidence|counter_evidence", "evidence": [], "confidence": 0.0},
      "learning_action": {"judgment": "supported|partially_supported|no_evidence|counter_evidence", "evidence": [], "confidence": 0.0},
      "ai_native": {"judgment": "supported|partially_supported|no_evidence|counter_evidence", "evidence": [], "confidence": 0.0}
    },
    "ability_level": 1,
    "ability_level_evidence": [],
    "overall_confidence": 0.0,
    "strengths": [],
    "risks": [],
    "unknowns": [],
    "interview_plan": {"focus_areas": [], "risk_items": [], "questions": []},
    "model_recommendation": "advance|hold|reject"
  }
}
```

All scores and confidence values must be finite and within range. Use complete objects only; never return prose as a fallback.

Before the final ordinary assistant response, verify that the complete response is valid JSON and its only top-level key is `candidate_assessments`.

## Isolated PDF/OCR failure

If and only if `read_pdf` explicitly reports an unreadable PDF, failed scanned-page OCR, or empty extracted text, submit this minimal safe object instead of inventing scores:

```json
{
  "candidate_assessments": {
    "schema_version": "2.0",
    "status": "extraction_failed",
    "batch_id": "...",
    "candidate_id": "first 16 lowercase hex characters of source sha256",
    "candidate_name": "unknown",
    "source": {
      "name": "...",
      "sha256": "64 lowercase hex characters",
      "format": ".pdf",
      "extraction_mode": "read_pdf_tool",
      "extraction_quality": "unusable",
      "extraction_warnings": ["concise safe diagnostic without resume text"]
    },
    "failure": {
      "stage": "pdf_ocr",
      "code": "pdf_extraction_failed",
      "message": "concise actionable diagnostic without raw resume text"
    }
  }
}
```

This exception applies only to confirmed document extraction failure. Tool-independent reasoning errors, schema mistakes, non-structured output, and missing required assessment fields must not be disguised as extraction failure.
