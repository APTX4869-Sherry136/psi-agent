-- Workflow A: uploaded resumes -> talent pool -> Human initial review -> interview records.

const resume_approval:Workflow;

const load_defaults_step:Step;
const stage_resume_files_step:Step;
const extract_standard_step:Step;
const extract_resume_step:Step;
const analyze_resume_step:Step;
const validate_assessments_step:Step;
const cleanup_temporary_files_step:Step;
const assert_initial_review_ready_step:Step;
const stage_initial_review_step:Step;
const initial_human_review_step:Step;
const collect_initial_decisions_step:Step;
const prepare_interviews_step:Step;
const persist_interview_handoffs_step:Step;

const defaults_loader:Program,Executor;
const resume_file_stager:Program,Executor;
const document_extractor:Program,Executor;
const temporary_file_cleaner:Program,Executor;
const assessment_validator:Program,Executor;
const workflow_ready_assertion:Program,Executor;
const interview_handoff_persister:Program,Executor;
const resume_analyzer:Agent,Executor;
const talent_pool_agent:Agent,Executor;
const interview_agent:Agent,Executor;
const initial_reviewer:Human,Executor;

const read:Tool;
const read_pdf:Tool;
const feishu_bitable_list_records:Tool;
const feishu_bitable_create_record:Tool;
const high:ReasoningEffort;
const medium:ReasoningEffort;

const resume_files:Artifact<List>;
const staged_resume_files:Artifact<List>;
const resume_staging_manifest:Artifact;
const standard_files:Artifact<List>;
const target_role:Artifact;
const batch_id:Artifact;
const feishu_config:Artifact;
const resume_file:Artifact;
const standard_file:Artifact;
const extracted_standards:Artifact<List>;
const standard_extraction_receipts:Artifact<List>;
const extracted_resumes:Artifact<List>;
const resume_extraction_receipts:Artifact<List>;
const extracted_resume:Artifact;
const candidate_assessments:Artifact<List>;
const validated_candidate_assessments:Artifact;
const assessment_validation_manifest:Artifact;
const cleanup_receipt:Artifact;
const cleanup_scope_manifest:Artifact;
const talent_pool_manifest:Artifact;
const initial_human_response:Artifact;
const initial_decision_bundle:Artifact;
const interview_manifest:Artifact;
const interview_record_ids:Artifact<List>;
const interview_handoff_receipt:Artifact;

workflow resume_approval {
    input_workflow(resume_approval) == [resume_files];
    output_workflow(resume_approval) == [
        validated_candidate_assessments,
        talent_pool_manifest,
        initial_decision_bundle,
        interview_manifest,
        interview_record_ids,
        interview_handoff_receipt
    ];
    max_concurrency(resume_approval) == 4;
    workflow_timeout(resume_approval) == 3600;

    program_path(defaults_loader) == "./flows/workflows/resume-approval/programs/load_defaults.py";
    program_path(resume_file_stager) == "./flows/workflows/resume-approval/programs/stage_resume_files.py";
    program_path(document_extractor) == "./flows/workflows/resume-approval/programs/extract_document.py";
    program_path(temporary_file_cleaner) == "./flows/workflows/resume-approval/programs/cleanup_extracted_text.py";
    program_path(assessment_validator) == "./flows/workflows/resume-approval/programs/validate_candidate_assessments.py";
    program_path(workflow_ready_assertion) == "./flows/workflows/resume-approval/programs/assert_workflow_ready.py";
    program_path(interview_handoff_persister) == "./flows/workflows/resume-approval/programs/persist_interview_handoffs.py";

    step_name(load_defaults_step) == "Load role, standards, batch, and Feishu configuration";
    step_instruction(load_defaults_step) == "Load local configuration and select one explicit active job requirement. Never infer the role from a resume.";
    step_executor(load_defaults_step) == defaults_loader;
    consumes(load_defaults_step) == [resume_files];
    produces(load_defaults_step) == [standard_files, target_role, batch_id, feishu_config];
    step_timeout(load_defaults_step) == 180;

    step_name(stage_resume_files_step) == "Stage uploaded resume files";
    step_instruction(stage_resume_files_step) == "Copy only trusted Feishu attachment paths or workspace files into the SHA-addressed workflow inbox and deduplicate identical content.";
    step_executor(stage_resume_files_step) == resume_file_stager;
    consumes(stage_resume_files_step) == [resume_files, batch_id];
    produces(stage_resume_files_step) == [staged_resume_files, resume_staging_manifest];
    step_timeout(stage_resume_files_step) == 180;

    step_name(extract_standard_step) == "Extract one scoring standard";
    step_instruction(extract_standard_step) == "Extract one complete scoring or interview standard without changing its meaning.";
    step_executor(extract_standard_step) == document_extractor;
    foreach_item(extract_standard_step, standard_file) == standard_files;
    consumes(extract_standard_step) == [standard_file];
    produces(extract_standard_step) == [extracted_standards, standard_extraction_receipts];
    step_timeout(extract_standard_step) == 180;

    step_name(extract_resume_step) == "Extract one staged resume";
    step_instruction(extract_resume_step) == "Inspect one staged resume and return safe extraction metadata. PDF content is read later through read_pdf.";
    step_executor(extract_resume_step) == document_extractor;
    foreach_item(extract_resume_step, resume_file) == staged_resume_files;
    consumes(extract_resume_step) == [resume_file];
    produces(extract_resume_step) == [extracted_resumes, resume_extraction_receipts];
    step_timeout(extract_resume_step) == 180;

    step_name(analyze_resume_step) == "Match and analyze one resume";
    step_instruction(analyze_resume_step) == "./instructions/analyze-resume.md";
    step_executor(analyze_resume_step) == resume_analyzer;
    foreach_item(analyze_resume_step, extracted_resume) == extracted_resumes;
    consumes(analyze_resume_step) == [extracted_resume, extracted_standards, target_role, batch_id];
    produces(analyze_resume_step) == [candidate_assessments];
    step_timeout(analyze_resume_step) == 600;
    max_attempts(analyze_resume_step) == 2;

    step_name(validate_assessments_step) == "Validate the complete candidate batch";
    step_instruction(validate_assessments_step) == "Isolate explicit PDF/OCR extraction failures, but fail the complete batch for malformed assessments, illegal scores, or duplicate candidates before any Feishu operation.";
    step_executor(validate_assessments_step) == assessment_validator;
    consumes(validate_assessments_step) == [
        candidate_assessments,
        extracted_resumes,
        extracted_standards,
        target_role,
        batch_id
    ];
    produces(validate_assessments_step) == [
        validated_candidate_assessments,
        assessment_validation_manifest
    ];
    step_timeout(validate_assessments_step) == 180;

    step_name(cleanup_temporary_files_step) == "Delete temporary resume and extracted-text copies";
    step_instruction(cleanup_temporary_files_step) == "Delete only SHA-addressed temporary files declared by the staging and extraction outputs after the complete batch has been analyzed.";
    step_executor(cleanup_temporary_files_step) == temporary_file_cleaner;
    consumes(cleanup_temporary_files_step) == [staged_resume_files, extracted_resumes, extracted_standards, candidate_assessments];
    produces(cleanup_temporary_files_step) == [cleanup_receipt, cleanup_scope_manifest];
    step_timeout(cleanup_temporary_files_step) == 180;

    step_name(assert_initial_review_ready_step) == "Stop blocked batches before Feishu or Human review";
    step_instruction(assert_initial_review_ready_step) == "Exit successfully only when assessment validation is complete, error-free, and contains at least one assessable candidate. Produce no stdout.";
    step_executor(assert_initial_review_ready_step) == workflow_ready_assertion;
    consumes(assert_initial_review_ready_step) == [
        validated_candidate_assessments,
        assessment_validation_manifest
    ];
    depends_on(assert_initial_review_ready_step, cleanup_temporary_files_step) == True;
    step_timeout(assert_initial_review_ready_step) == 180;

    step_name(stage_initial_review_step) == "Create talent-pool initial snapshots";
    step_instruction(stage_initial_review_step) == "./instructions/stage-initial-review.md";
    step_executor(stage_initial_review_step) == talent_pool_agent;
    consumes(stage_initial_review_step) == [validated_candidate_assessments, target_role, batch_id, feishu_config];
    depends_on(stage_initial_review_step, assert_initial_review_ready_step) == True;
    produces(stage_initial_review_step) == [talent_pool_manifest];
    step_timeout(stage_initial_review_step) == 600;
    max_attempts(stage_initial_review_step) == 2;

    step_name(initial_human_review_step) == "Human initial review in talent pool";
    step_instruction(initial_human_review_step) == "./instructions/prepare-initial-human-review.md";
    step_executor(initial_human_review_step) == initial_reviewer;
    consumes(initial_human_review_step) == [talent_pool_manifest, cleanup_receipt];
    produces(initial_human_review_step) == [initial_human_response];

    step_name(collect_initial_decisions_step) == "Read initial decisions";
    step_instruction(collect_initial_decisions_step) == "./instructions/collect-initial-decisions.md";
    step_executor(collect_initial_decisions_step) == talent_pool_agent;
    consumes(collect_initial_decisions_step) == [initial_human_response, talent_pool_manifest, validated_candidate_assessments, target_role, batch_id, feishu_config];
    produces(collect_initial_decisions_step) == [initial_decision_bundle];
    step_timeout(collect_initial_decisions_step) == 300;
    max_attempts(collect_initial_decisions_step) == 2;

    step_name(prepare_interviews_step) == "Prepare interview records and cohort comparison";
    step_instruction(prepare_interviews_step) == "./instructions/prepare-interviews.md";
    step_executor(prepare_interviews_step) == interview_agent;
    consumes(prepare_interviews_step) == [initial_decision_bundle, target_role, batch_id, feishu_config];
    produces(prepare_interviews_step) == [interview_manifest];
    step_timeout(prepare_interviews_step) == 600;
    max_attempts(prepare_interviews_step) == 2;

    step_name(persist_interview_handoffs_step) == "Persist private interview handoffs";
    step_instruction(persist_interview_handoffs_step) == "Persist one private sanitized assessment handoff per exact Feishu interview record id and return the ids required by the later interview-conclusion workflow.";
    step_executor(persist_interview_handoffs_step) == interview_handoff_persister;
    consumes(persist_interview_handoffs_step) == [
        interview_manifest,
        initial_decision_bundle,
        validated_candidate_assessments
    ];
    produces(persist_interview_handoffs_step) == [interview_record_ids, interview_handoff_receipt];
    step_timeout(persist_interview_handoffs_step) == 180;

    allowed_tool(resume_analyzer, read);
    allowed_tool(resume_analyzer, read_pdf);
    agent_system_prompt(resume_analyzer) == "You are a conservative evidence-based resume assessor. Match only against the explicit role and distinguish unknown from negative evidence. Do not call submit_step_result: this provider does not reliably encode this step's long function-call arguments as valid JSON. After using tools only for required reads, return exactly one valid JSON object with candidate_assessments as its sole top-level key in ordinary assistant content, with no Markdown or prose. This step-specific instruction overrides the generic instruction to submit through the tool.";
    reasoning_effort(resume_analyzer) == medium;
    max_output_tokens(resume_analyzer) == 32768;
    max_turns(resume_analyzer) == 10;

    allowed_tool(talent_pool_agent, feishu_bitable_list_records);
    allowed_tool(talent_pool_agent, feishu_bitable_create_record);
    agent_system_prompt(talent_pool_agent) == "You maintain a concise ten-column Chinese talent pool. Every user-facing value and narrative summary must be written in Simplified Chinese; translate internal English enums and preserve foreign text only for exact proper nouns without an established Chinese name. Use exact visible-row fingerprints for create idempotency, preserve Human decisions, join checkpoint rows by Feishu record_id, and fail closed on duplicates, ambiguity, or untranslated English output.";
    reasoning_effort(talent_pool_agent) == medium;
    max_output_tokens(talent_pool_agent) == 12288;
    max_turns(talent_pool_agent) == 24;

    allowed_tool(interview_agent, feishu_bitable_list_records);
    allowed_tool(interview_agent, feishu_bitable_create_record);
    agent_system_prompt(interview_agent) == "You compare approved candidates and create concise Chinese interview rows with no technical metadata or separate evidence columns. Make the interview focus detailed and decision-oriented, return each exact Feishu record_id for the private local handoff, and never create a row for a rejected or extraction-failed candidate.";
    reasoning_effort(interview_agent) == high;
    max_output_tokens(interview_agent) == 12288;
    max_turns(interview_agent) == 24;
}
