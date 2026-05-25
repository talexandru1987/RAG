=== SECTION 1 — HIGH-LEVEL ORDER THE PDF WANTS YOU TO FOLLOW ===
Sources: Task Workflow (pp. 11-12)

1. Review the task description first and note the requirements, constraints, language, and expected output.
2. Build the rewritten prompt so it contains the necessary end-to-end functionality and overall software-system design needed to satisfy the task description.
3. Include an Expected Interface section that covers every newly introduced file, function, or class an external application or test suite will interact with; focus on public interfaces, not helper functions.
4. Use TDD to build unit tests that cover all requirements that are testable without being overly specific.
5. Write rubrics for the important requirements that are not evaluated through unit tests.
6. Ensure the final coverage is complete: tests + rubrics together must cover the rewritten-prompt requirements.

=== SECTION 2 — CREATING THE PROMPT FROM THE SEED ===
Sources: STEP 0 (pp. 14-16), STEP 1a (pp. 16-20), FAQ (p. 72)

A. What you MUST review from the seed before rewriting
- Task Type: understand the application category/problem domain.
- Task Coding Language: determine whether a specific language is required or whether "any" language is allowed.
- Short Description: preserve the global constraints that apply to all tasks.
- Task Description: treat this as the most important input.

B. What the Short Description’s global constraints require you to preserve
- Maintain professional freelance development standards.
- If the task includes a UI, it must be clean, usable, and functional.
- All core user flows must work correctly.
- No live data fetching or external dataset downloads are allowed.
- Any required dataset must be included locally in the repository.
- Unit tests should cover functional requirements.
- Rubrics should cover UI/design aspects that cannot be tested automatically.
- For rubric-only coverage here, the PDF says to limit to the top 30 most important criteria.

C. How the PDF says to transform the Task Description into the rewritten prompt
- Make requirements specific and unambiguous.
- Expand vague descriptions into concrete functionality.
- Ensure logical consistency across all requirements.
- Remove or resolve contradictions.
- Fill in reasonable technical details when necessary.
- The final prompt should give the AI agent enough clarity to implement the system and let you generate correct tests without guessing missing requirements.

D. Tech-stack rules while rewriting
- If the task coding language is fixed, follow it.
- If it is unrestricted / "Any," you may define an appropriate tech stack in the rewritten prompt.
- FAQ clarification: you should generally follow the tech stack specified in the prompt; if the prompt does not define a stack, you can choose one that solves the problem.
- FAQ clarification: the rewritten prompt should be fully closed-ended: "Yes." (p. 72)

E. Things the PDF says are NOT part of the rewritten prompt unless actually sourced
- Budget and timeline are not part of the task description or rewritten prompt unless they come from a real freelance source. (FAQ, p. 72)

=== SECTION 3 — VISUAL / UI CONSTRAINTS THAT AFFECT THE REWRITTEN PROMPT ===
Sources: Visual Asset Compliance (p. 16), STEP 1b warnings (pp. 26-27), Appendix rubric examples (p. 74)

1. If the task involves visuals, the PDF says:
- Assets must be 100% commercially free to use.
- Assets must be 100% OK for AI/ML development use.
- Do not include assets requiring a paid license, attribution (unless specified), or restrictive copyright tags.
- Use sources like Google Fonts, Lucide/Heroicons, or Pexels where applicable.
- If unsure, use an image placeholder.
- "Do NOT USE any content from Unsplash!"

2. If the task is frontend/fullstack:
- Use Instruction Following rubrics to cover UI design requirements.
- If you do NOT want to cover many UI-design requirements, do NOT include design asks in the rewritten prompt.
- When building a website, ensure the UI meets professional freelance standards and all user flows are fully functional.
- Even if UI design is not a strong requirement in the seed, the site should still look good / acceptable for freelance work standards.

=== SECTION 4 — STEP 1A: REWRITTEN PROMPT RULES ===
Sources: STEP 1a (pp. 16-20), promptchecker material (pp. 30-32)

A. What the rewritten prompt is supposed to be
- The PDF says the first step is to transform the raw task description into a structured prompt.
- That prompt functions as a "Job Application/Freelance Brief" for the AI agent.

B. Core qualities the prompt MUST have
- Clarity: the goal and tech stack must be unambiguous.
- Context: include all information needed for the agent to create the correct tests and the Golden Patch.
- Expected Interface: define every newly introduced public file/function/class external code or tests will touch.

C. Mandatory Expected Interface inclusion
- Exact wording on p. 16: "You HAVE TO include the complete Expected Interface section in your re-written prompt!"
- Failure to do so "will directly result in a bad quality task."

D. Common prompt structure guidance
- Pattern A (most common):
  1. # Title
  2. ## Description / Context
  3. ## Tech Stack
  4. ## Key Requirements
  5. ## Expected Interface
  6. ## Current State
- Pattern B (larger/more detailed tasks):
  1. # Title
  2. ## Description
  3. ## Current State
  4. ## Required Implementation
  5. ## Expected Interface
  6. ## Deliverables / Acceptance Criteria

E. Observational guidance from the PDF
- The intro paragraph is the task_description: the casual 1-3 sentence client brief before the structured sections.
- "Current State" is almost always "Empty repository with test files only."
- Expected Interface is embedded in the problem statement, not a separate column.
- Expected Interface often makes up 30-70% of the total content.
- Granularity varies: simple tasks may have 4-6 interface entries; complex tasks may have 20-40+.

=== SECTION 5 — EXPECTED INTERFACE RULES ===
Sources: STEP 1a (pp. 17, 19, 31-32), FAQ coverage note (p. 70), Appendix "What is the Expected Interface?" (pp. 76-78)

A. What every Expected Interface entry should contain
- Path
- Name
- Type
- Input
- Output
- Description

B. Additional language-specific fields when applicable
- TypeScript/Java: Inheritance / implements
- Go: Embedding / implements
- Python: Bases / overrides
- Annotations / decorators as relevant

C. Additional hard rules about Expected Interface
- There should be an Expected Interface for every test case.
- The Expected Interface should represent the natural entry point a user or dependent system would interact with.
- It must not dictate helper logic or internal architecture.

D. Appendix guidance on how Expected Interface should be designed
- Define minimal surface area.
- Use strict typing for inputs/outputs.
- Be implementation agnostic.
- Exclude internal state variables and helper functions.
- Exclude file structures unless the prompt inherently requires them (for example, a pipeline-style task).

E. Testing consequence of Expected Interface design
- Evaluation scripts should interact with the solution solely through the Expected Interface.
- If you need to test internal logic directly, the PDF says the Expected Interface is likely poorly designed, or that requirement should be verified with rubrics instead.
- FAQ clarification: "The Expected Interface must also be tested."

=== SECTION 6 — DETERMINISM / CLOSED-ENDED PROMPT RULES ===
Sources: Determinism Rule (pp. 20, 27-29), FAQ (p. 72)

1. Mandatory rule
- The rewritten prompt MUST act as a strict state machine.
- It must enforce a single, predictable execution path.
- The prompt must be fully closed-ended.

2. Strong warning
- The PDF says: "Any prompt containing optionality, soft constraints, or open-ended scopes will be immediately disabled."

3. Mandatory phrasing
- Use direct, imperative commands such as "You MUST," "Implement," or "Create."

4. Forbidden language unless the Task Description itself specifies it
- "or"
- "alternatively"
- "either X or Y"
- "recommended"
- "should"
- "etc."
- "you can"
- "something like"
- "relevant technologies"

5. Boundary rule
- Define an exhaustive, finite list of every tool and technology required.
- Do not leave tool/technology choices open-ended.

6. Step 1c audit checks you are supposed to run on the prompt
- Check 1: Linguistic Non-Determinism / linter
  - Audit for Optionality Trap
  - Audit for Soft Constraint Trap
  - Audit for Open-Ended Scope Trap
  - Audit for Permission Trap
- Mandatory audit protocols:
  - Keyword Sweep: explicitly scan for forbidden words and highlight the exact sentence if found.
  - "What If" Test: for every sentence, ask whether an LLM could legally decide NOT to do it; if yes, the prompt fails determinism.
- Check 2: Structural & Guideline Compliance
  - Verify Pattern A or B structure.
  - Verify complete Expected Interface coverage.
  - Verify 100% alignment with the Expected Interface schema.
  - Verify the Tech Stack is unambiguous.
- The PDF specifically says to use promptchecker.md from the System Prompt Folder for this check.

=== SECTION 7 — REQUIREMENT EXTRACTION FROM THE REWRITTEN PROMPT ===
Sources: STEP 1b (pp. 25-27), coverage FAQ (pp. 70-73)

Important note:
- The PDF does NOT state a separate standalone "requirement extraction document" or special extraction file/template.
- The closest relevant rule is STEP 1b, which tells you how to separate requirements from the rewritten prompt for test/rubric coverage.

A. The required separation
Your prompt requirements should be separated into 2 main categories:
1. Requirements that can be tested with unit tests that are NOT overly specific.
2. Requirements that can only be tested with rubrics because they are:
   a. Too overly specific to be covered by unit tests, or
   b. Only coverable by rubrics.

B. Rubric-side limit
- For category 2, cover up to the TOP 30 MOST IMPORTANT explicitly mentioned criteria in the rubric part that are not tested by unit tests.

C. Requirement philosophy: Specificity vs. Nice-to-Have
- Overly Specific:
  - Definition: verifies a detail never explicitly or implicitly mentioned in the prompt.
  - Allowed in: NONE.
  - The PDF calls this a Critical Failure.
- Nice to Have (Implicit):
  - Definition: verifies a standard expectation implicitly mentioned.
  - Allowed in: Rubrics Only, weight 1.
- Nice to Have (Explicit):
  - Definition: verifies a feature explicitly labeled Optional / Recommended / Nice to Have.
  - Allowed in: Rubrics Only, weight 1.

D. Coverage clarifications later in the FAQ
- Some requirements are covered by unit tests; others by rubrics.
- Requirements may overlap between unit tests and rubrics, but none should be missed.
- Backend requirements should primarily be covered by unit tests.
- Frontend requirements and things that cannot be unit tested should be covered by rubrics.
- You can write frontend unit tests, but rubrics must cover anything unit tests cannot verify.
- FAQ also says rubrics should be based on the rewritten prompt and "cover every explicit requirement in the prompt."

E. What should NOT go into the rewritten prompt
- The PDF explicitly says test cases and rubrics should NOT be included in the rewritten prompt itself.
- They are external evaluation mechanisms, not prompt requirements.

=== SECTION 8 — TEST GENERATION RULES ===
Sources: STEP 2 general testing guidance (pp. 35-37), STEP 2a (pp. 37-38), FAQ (pp. 70-73), Expected Interface appendix (pp. 76-78)

A. Core test philosophy
- The test suite must prove the code works, not just that the code exists.
- There is a zero-tolerance policy for static string matching / keyword-grepping.
- Static testing is FAIL.
- Functional testing is PASS.

B. The "Comment Trap"
- Static tests can falsely pass on comments / dead text.
- Therefore tests must execute behavior, not search for words.

C. Black-box principle
- Treat the Golden Patch as a black box.
- Interact only through the Expected Interface:
  - API endpoints
  - public class methods
  - CLI commands
- Do NOT mock or patch internal helper functions.
- Verify behavior and side effects without depending on how the code achieved them.

D. Deterministic outcome requirements
- The same test suite MUST fail on an empty codebase.
- The same test suite MUST pass once the Golden Patch is applied.
- Tests must be agnostic to valid implementation differences not specified in the prompt.

E. The PDF’s "Golden Zone" for tests
- Use functional testing, not string matching.
- Be result-oriented: input X -> assert output Y.
- Requirement mapping: every major backend requirement in the prompt should have a functional test.
- Overly broad fail examples:
  - only checking files exist
  - only checking dependencies are listed
- Overly specific fail examples:
  - mandating private method names
  - mandating internal import paths
  - testing "best practices" not mentioned in the prompt
  - failing because a variable/file name differs when the prompt did not specify it

F. Specific F2P / TDD rules
- "The unit tests should NOT be overly specific to your golden solution."
- If something is impossible to cover by the prompt without becoming overly specific, use a rubric instead.
- "F2P tests are mandatory."
- Only skip F2P when the tests would be too prescriptive / overly specific.
- If you do have test cases, there should be a Before vs. After comparison after the solution is implemented.
- The project encourages TDD:
  1. Build the unit tests that cover backend requirements first.
  2. Check coverage.
  3. Baseline execution before implementation.
  4. Build/fix the Golden Patch.
  5. Re-run after implementation.
  6. Then write rubrics for the top 30 most important requirements unit tests cannot cover.

G. Exact before/after expectations
- Before: run against empty codebase; the resulting JSON should show the tests FAILED.
- After: run against Golden Patch; the resulting JSON should show the same tests PASSED.
- FAQ clarification: tests should FAIL, not crash the program.

H. Backend vs. frontend test guidance
- Backend tests are required.
- Frontend does not require unit tests.
- Use rubrics for frontend requirements instead.
- You can still write frontend unit tests, but rubrics must cover what unit tests cannot validate.

I. If the prompt mentions some number of tests but more are needed
- The PDF says you may add more tests if necessary.
- Those tests do not need to be mentioned in the rewritten prompt, because tests are external evaluation mechanisms.

J. Test design guidance from the Expected Interface appendix
- Test cases primarily verify:
  1. Input/Output
  2. Side-effects

=== SECTION 9 — TEST OVER-SPECIFICITY AUDIT RULES ===
Sources: STEP 2b (pp. 45-47)

A. Audit doctrine
- Zero tolerance.
- Any test that mandates an implementation detail not explicitly found in the prompt is a Critical Violation.

B. Checks the PDF says to apply
- Ghost Requirement Check:
  - If a test asserts a detail not explicitly in the prompt, it is overly specific.
  - Implicit exception: only technically unavoidable backend requirements are allowed.
- Implementation Trap / brittle mocks:
  - A test should not fail just because the developer used a different valid import style or internal structure.
- Interface Fidelity:
  - Tests must only use public attributes/methods defined in the Expected Interface.

C. Audit thresholds
- Threshold: 0%.
- A single overly specific test means FAIL for the suite.
- Every testable requirement in the prompt must be covered by at least one test case.
- The PDF’s final checklist asks whether every Key Requirement and Expected Interface point is validated.

=== SECTION 10 — TEST STACK / TOOLING GUIDANCE THAT AFFECTS F2P TESTS ===
Sources: Precautionary Tech Stack & Compatibility Guide (p. 50)

1. If the seed says coding language = "Any"
- You may choose the stack.
- But do NOT choose a language/framework you are not highly comfortable with.

2. High-risk vs. recommended choices
- Databases:
  - Avoid: PostgreSQL, MongoDB
  - Prefer: SQLite, in-memory, local JSON/text
- Testing:
  - Avoid: Jest, Playwright
  - Prefer: Pytest or Vitest
- Languages:
  - For first task, avoid: Go, Rust
  - Prefer: Python or Node.js / TypeScript / JavaScript

3. Why this guidance exists
- The PDF says some technologies require background processes or heavy dependencies that frequently fail inside the required Docker/F2P environment.

=== SECTION 11 — RUBRIC GENERATION RULES ===
Sources: STEP 3a (pp. 50-52), FAQ (pp. 70-73), Rubrics appendix (pp. 77-78)

A. What a rubric is
- A rubric is a set of clear, specific requirements describing what a strong response to your generated prompt must contain.

B. Minimum/maximum size
- Minimum: 5 criteria
- Maximum: 30 criteria
- Scope: top 30 most important requirements from the rewritten prompt that CANNOT be covered by agnostic unit tests

C. Mandatory rubric qualities
- Not overly specific
- Atomic
- Self-contained
- Verifiable
- Positive phrasing

D. Weight rules
- Allowed weights only:
  - 5 = Mandatory
  - 3 = Important
  - 1 = Nice to have / Optional
- "Do NOT select 2 or 4 as weights."

E. Rubric dimensions the PDF defines
1. Instruction Following
2. Code Correctness
3. Code Quality
4. Code Clarity
5. Code Efficiency

F. Scoring rules
- PASS / Criteria Fully Met:
  - briefly state the criterion was met based on observed output
- FAIL / Not Met:
  - name the blocking issue or specific problem

G. What rubrics are for, according to the appendix
- Constraint adherence
- Architectural checks
- Qualitative assessment
- White-box evaluation of things that are hard to assert programmatically

H. FAQ clarifications
- If a rubric criterion is already covered by unit tests, you can still include it, but this should be rare.
- For general requirements like tech stack, grouping related items into one rubric is acceptable.
- For non-general requirements / specific features, try to separate them into individual rubric criteria whenever possible.

=== SECTION 12 — RUBRIC COVERAGE / QUALITY AUDIT RULES ===
Sources: STEP 3b (pp. 53-56), coverage FAQ (pp. 70-71)

A. Coverage target
- Unit tests + rubrics together must perform 100% coverage of prompt requirements.

B. What the Step 3b checker evaluates for tests
For each test:
- name
- short description
- requirement it maps to
- quality:
  - FAIL if not relevant
  - FAIL if overly_specific
  - FAIL if overlapped
  - FAIL if framing is poor/ambiguous
  - PASS if correct, relevant, non-overlapping

C. What the Step 3b checker evaluates for rubrics
For each rubric:
- requirement it maps to
- quality:
  - FAIL if atomicity is violated
  - FAIL if not self-contained
  - FAIL if not relevant
  - FAIL if overly specific
  - FAIL if overlapped
  - FAIL if framing is ambiguous
  - PASS if correct, relevant, non-overlapping, and well-framed

D. Missing-coverage checks
- missing rubrics
- missing tests
- overall coverage
- per-requirement coverage
- reason for coverage decisions

=== SECTION 13 — APPENDIX GUIDANCE FOR WRITING GOOD RUBRICS ===
Sources: Appendix examples (pp. 73-75)

A. Instruction Following rubric guidance
Good:
- restate the exact requirement in a way that is checkable
- examples include:
  - must be implemented in Python 3
  - output must be valid JSON
  - UI must make the next step visually obvious
  - UI must have clear visual hierarchy
  - UI must show visible loading/success/error feedback
Bad:
- vague wording such as "follows instructions well"
- negative phrasing such as "does not break the rules"
- not-self-contained references to allowed libraries without restating the requirement

B. Code Correctness rubric guidance
Good:
- explicit input -> expected output
- explicit edge-case behavior
- explicit required exception/error behavior
Bad:
- vague wording like "logic is mostly correct"
- negative wording like "code does not fail"
Tip:
- correctness rubrics are easiest to make self-contained when they specify explicit inputs/outputs or explicit error behavior

C. Code Quality rubric guidance
Good:
- avoids hard-coded values
- uses configurable parameters
- uses modular functions to separate concerns
- avoids fragile assumptions about input structure
Bad:
- "the code is high quality"
- "the code is not messy"

D. Code Clarity rubric guidance
Good:
- clear, descriptive names
- logical organization into readable sections
Bad:
- "the code looks clean"
- "the code is not confusing"

E. Code Efficiency rubric guidance
Good:
- avoids redundant loops and repeated computation
- uses a single pass where appropriate
- avoids unnecessary intermediate data structures
Bad:
- "the code is fast"
- "the solution is not inefficient"

=== SECTION 14 — SPECIAL WARNINGS / CAVEATS THE PDF REPEATS ===
Sources: Resources warning (p. 14), STEP 1c warning (p. 35), STEP 2b warning (p. 47), STEP 3b warning (p. 56), FAQ (pp. 72-73)

1. Off-platform linter/system prompts are guides only.
- They are NOT the source of truth.
- You remain responsible for correctness.

2. The rewritten prompt must stay closed-ended and deterministic.
- Optionality, soft constraints, and open-ended scope are disallowed.

3. Tests and rubrics are external evaluators, not part of the rewritten prompt.

4. Avoid overly specific unit tests.
- Do not fail valid solutions because of unspecified file names, import styles, private methods, internal structure, or unprompted best practices.

5. If a frontend/fullstack prompt includes design asks, you are taking on the rubric burden for those design asks.

6. If the task involves a specific website clone/layout clone, FAQ says that should be flagged; tasks should not involve cloning specific website designs.

7. The PDF’s consistent allocation rule is:
- Backend behavior -> primarily unit tests
- Frontend behavior / UI / qualitative / non-programmatically-checkable items -> rubrics
- Nothing should be missed