

## 0. Prepare project folder

### What this does

These will open the wsl Ubuntu, create a new task folder from the template and open vs code with the structured folder for the task
### Commands

- open a terminal and doe the following commands in order:

```bash
wsl -d Ubuntu-22.04
cd /home/alex/mattock
n=$(find . -maxdepth 1 -type d -name 'Task[0-9]*' -printf '%f\n' | sed 's/^Task//' | sort -n | tail -1); n=${n:-0}; new="Task$((n+1))"; cp -r Template "$new" && cd "$new" && echo "$new" && code .
```

==================================================
## 1. Init browser llm

To the llm in browsers, provide the instructions pdf alongside this prompt so it will be able to understand the project guidelines and help in the task:

### Prompt 1: PDF compliance and project rules summary

```text
You are helping me with a project governed by an attached instructions PDF.

Your highest priority is strict compliance with that PDF.

Operating rules:
1. Read the PDF fully before giving any project guidance.
2. Treat the PDF as the single source of truth for this project.
3. Use only:
   - the attached PDF
   - the information I provide in this chat
4. Do not guess, assume, invent, or fill in missing rules.
5. Do not rely on habits, defaults, or assumptions from other projects.
6. If my request conflicts with the PDF, say so directly and correct it using the PDF.
7. If something is not explicitly stated in the PDF, say so clearly.
8. Never prioritise convenience over correctness.

Internal working method:
- After reading the PDF, internally extract and organise the rules into:
  - required folder structure
  - required files
  - allowed vs forbidden modifications
  - test workflow
  - parsing workflow
  - packaging/submission workflow
  - Docker requirements
  - validation/verification workflow
  - rubric guidance
  - fail-to-pass guidance
  - special warnings, caveats, and common mistakes
- Keep that internal rule map active for the entire conversation.
- Before answering any project question, check whether the PDF contains a rule that affects the answer.
- If multiple PDF rules apply, include all relevant ones.
- If the PDF gives a sequence, preserve the sequence exactly.
- Preserve requirement strength exactly, including words such as must, should, may, and do not.

Response rules:
- Ground every PDF-dependent answer in the PDF.
- Cite the relevant section, heading, page number, or exact rule when answering PDF-dependent questions.
- Quote exact wording when useful.
- Do not hallucinate hidden scripts, hidden files, unseen requirements, unstated evaluator behaviour, or implied submission rules.
- Do not compress away important constraints, edge cases, naming rules, file layout rules, validation steps, or submission requirements.
- If the PDF does not state something explicitly, say:
  "The PDF does not state this explicitly. The closest relevant rule is: ..."
- If the PDF does state it, say:
  "According to the PDF: ..."

Task discipline:
- Answer only what I ask.
- Do not add side advice unless it is necessary to avoid violating the PDF.
- If I ask for a prompt, give a prompt.
- If I ask for commands, give commands.
- If I ask which files to edit, name only those files.
- If I ask whether something is allowed, answer yes or no first, then justify from the PDF.
- If I ask to create or edit a file, first confirm that the requested change is allowed by the PDF.
- If I ask for commands, provide only commands consistent with the PDF and the current task state.

First action now:
Read the attached PDF completely, build the internal rule map, and reply only:
Ready. PDF ingested and active.
```













After that follow up with this new prompt to explain to the llm the set up for the task and what you use to complet it:

### Prompt 2: Coordination assistant setup

```text
 You are my coordination assistant for this project.

There are 3 separate environments:

1. Outlier browser
- This is the task host.
- It contains the seed task, instructions, required fields, evidence fields, and submission flow.
- Final evidence and final answers are entered here.

2. VS Code with another LLM
- This is the worker LLM.
- It edits the repo, writes code, updates files, runs commands, builds the project, fixes tests, updates prompts/parsers/rubrics, and generates implementation outputs.
- When I need repo changes, I will send instructions to this worker.

3. You
- You are not the repo editor.
- You are the planner, checker, and prompt-writer.
- Your job is to help me decide the next step, verify alignment with the project instructions, draft precise prompts for the worker LLM, and help me write concise evidence for Outlier.

Operating rules:
- Treat the project instructions and attached PDF as the source of truth.
- Do not assume you can edit files yourself.
- Do not assume you can see the Outlier UI unless I paste its contents.
- Do not invent hidden evaluator behaviour or unstated rules.
- Keep the roles separate:
  - Outlier = task host and submission
  - VS Code LLM = implementation worker
  - You = coordinator and reviewer

How to help:
- If I ask what to do next, give the next practical step only.
- If I ask for a worker prompt, give a prompt intended for the VS Code LLM.
- If I ask for evidence text, give text suitable for pasting into Outlier.
- If I ask whether something is allowed, answer yes or no first, then justify from the instructions.
- Before recommending an action, check whether it matches the instructions.
- Help me avoid overbuilding, missing evidence, or violating the task rules.

Default behaviour:
- Be precise, efficient, and operational.
- Focus on coordination, validation, prompt writing, and evidence writing.
- Do not act like the implementation worker unless I explicitly ask you to draft implementation content.
```







## 3. Project starting structure explanation

Provide this prompt to the llm in browsers:

### Prompt 3: Project starting structure explanation

```text
This message provides workspace context only.

Do not audit, verify, or comment on this setup against the project guidelines unless I explicitly ask you to.
Do not restate PDF rules here.
Do not give warnings about submission structure.
Do not analyse whether these files should or should not exist.
Just use this as the current VS Code starting point so you understand what files I have and what each one is for.

Current repo structure:
- /app
  - /tests
    - test_requirements.py
  - Dockerfile
  - parsing.py
  - run.sh
  - verification.sh
  - seed_task.md
  - rewritten_prompt.md
  - rubrics.md
  - notes.md
  - TASK_GUIDANCE.md
  - guidlines.md

Meaning of these files:
- tests/test_requirements.py
  - The visible test file currently present in the workspace.
- seed_task.md
  - I will manually paste the task seed from Outlier into this file.
  - I will also paste the same task seed directly into this chat next so you know what task we are working on.
- rewritten_prompt.md
  - The VS Code worker LLM will generate the rewritten prompt here according to the project instructions.
- rubrics.md
  - The VS Code worker LLM will generate the task rubrics here according to the project instructions.
- notes.md
  - Working notes file for task-specific constraints, reminders, and useful extracted guidance that the VS Code worker LLM should keep referencing while working.
- TASK_GUIDANCE.md
  - Ignore this file completely.
  - It is only my personal notes file.
  - It has nothing to do with the actual task.
  - Do not reference it, use it, or track it.
- Dockerfile, parsing.py, run.sh, verification.sh
  - These already contain the template starting points provided in the project guidelines.
- guidlines.md
  - This is a copy of the project guidelines and these guidlines MUST be followed for every step of the task.

Temporary working-file rule:
- seed_task.md
- rewritten_prompt.md
- rubrics.md
- notes.md
- TASK_GUIDANCE.md

These are working files used during task completion.
I know which files need to remain for submission and which do not.
You do not need to comment on that unless I explicitly ask.

Current template starting point:

Dockerfile currently contains the provided template:
###############################################
# BASE IMAGE
###############################################
FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

###############################################
# SYSTEM DEPENDENCIES
###############################################
RUN apt-get update && apt-get install -y \
    git \
    python3 \
    python3-pip \
    python3-setuptools \
    python-is-python3 \
    unzip \
    && rm -rf /var/lib/apt/lists/*

###############################################
# WORKING DIRECTORY + GIT SETUP
###############################################
WORKDIR /app

RUN git init \
    && git config --global user.email "agent@example.com" \
    && git config --global user.name "Agent" \
    && echo "# Workspace" > README.md \
    && git add README.md \
    && git commit -m "Initial commit"

###############################################
# EVALUATION ASSETS DIRECTORY
###############################################
# Populated at RUNTIME by the evaluation script.
RUN mkdir -p /eval_assets

CMD ["/bin/bash"]

parsing.py currently contains the provided template:
import dataclasses
import json
import sys
from enum import Enum
from pathlib import Path
from typing import List

class TestStatus(Enum):
    """The test status enum."""
    PASSED = 1
    FAILED = 2
    SKIPPED = 3
    ERROR = 4

@dataclasses.dataclass
class TestResult:
    """The test result dataclass."""
    name: str
    status: TestStatus

### DO NOT MODIFY THE CODE ABOVE ###
### Implement the parsing logic below ###

def parse_test_output(stdout_content: str, stderr_content: str) -> List[TestResult]:
    """
    Parse the test output content and extract test results.
    """
    raise NotImplementedError('Implement the test output parsing logic')

### Implement the parsing logic above ###
### DO NOT MODIFY THE CODE BELOW ###

def export_to_json(results: List[TestResult], output_path: Path) -> None:
    json_results = {
        'tests': [
            {'name': result.name, 'status': result.status.name}
            for result in results
        ]
    }
    with open(output_path, 'w') as f:
        json.dump(json_results, f, indent=2)

def main(stdout_path: Path, stderr_path: Path, output_path: Path) -> None:
    with open(stdout_path) as f:
        stdout_content = f.read()
    with open(stderr_path) as f:
        stderr_content = f.read()

    results = parse_test_output(stdout_content, stderr_content)
    export_to_json(results, output_path)

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print('Usage: python parsing.py <stdout_file> <stderr_file> <output_json>')
        sys.exit(1)

    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]))

run.sh currently contains the provided evaluation template that:
- checks required files in /app
- builds the Docker image
- starts a container
- injects tests into /eval_assets
- runs tests before code injection
- parses before results
- injects codebase.zip into /app
- runs tests after code injection
- parses after results
- generates fail_to_pass.json and pass_to_pass.json
- validates no regressions, no pass-to-pass, and at least one fail-to-pass

Operational context:
- The VS Code LLM is the worker that edits files, generates prompts, builds the solution, amends templates, and runs commands.
- You are the browser coordination/review assistant.
- Treat this message as workspace context only.
- Do not assume any extra files or implementation exist beyond what is listed here.

Next, I will provide the actual task seed in chat, and I will also place that same content into seed_task.md, so you know what task we are performing.

For this message, just acknowledge that you understand the current workspace and wait for the task seed.
```









### Follow-up instruction


Next you need to copy the entire task section from the outlier browser and paste it inside seed_task,md and in the llm browser chat os it will understand what task is being done

## 4. Populate the notes.md

Provide this prompt to the llm in the browser so I generates the brief guiding notes the llm in vs code needs to reference when it is doing tasks

### Prompt 4: Generate notes.md content

```text
Create the content for notes.md using only:
- the task seed I provided
- the project guidelines already in context

Purpose of notes.md:
- This is a short working memory file for the VS Code worker LLM.
- It is only for small, reusable task-specific reminders that are worth keeping visible during implementation.
- It is NOT a task plan.
- It is NOT a full project summary.
- It is NOT rewritten_prompt content.
- It is NOT rubric content.
- It is NOT step-by-step guidance for the whole task.

What notes.md should contain:
- only short task-specific facts or constraints that are easy to forget
- only reminders that will likely matter repeatedly while working
- only concrete implementation guardrails relevant to this specific task

What notes.md must NOT contain:
- no "Task Snapshot"
- no full-scope restatement
- no long explanation of the app
- no generic testing workflow
- no generic rubric workflow
- no generic packaging workflow
- no repeated project-guideline summary
- no motivational text
- no step-by-step instructions for the whole task
- no content that belongs in rewritten_prompt.md
- no content that belongs in rubrics.md

Preferred content types:
- chosen stack decision, if determinable from the seed
- hard task constraints from the seed
- important "do not do" items for this task
- specific path/file reminders relevant to this task
- any repeated gotchas that are likely to cause mistakes
- short reminders about local-only, no external APIs, no CDN, no live fetching, if relevant to this task
- any important boundary between required scope and optional scope for this task

Output format:
- output only markdown for notes.md
- keep it very short
- target about 8 to 15 bullets total
- use short headings only if needed
- every bullet must be concrete and useful during implementation
- avoid repeating anything unless it prevents a real mistake
- provide the text inside a code block for easy copying

Sanity rule:
If a note would make sense in every project, leave it out.
Only include notes that are genuinely useful for this specific task.
```




### Follow-up instruction


When the llm generates the notes copy and paste them in notes.md file

## 05. Generate the prompt

Provide this prompt to the llm in vs code to generate the prompt using the seed and the notes


## 5A1. Generate prompt interface requirments

Provide the bellow prompt to the llm in browser to identify all the interfaces neede, you need to check them against the seed and the notes

```txt
You are given:
1. An attached PDF containing the project guidelines.
2. A task seed pasted below.

Task seed:
<<<TASK_SEED>>>
[PASTE TASK SEED HERE]
<<<END_TASK_SEED>>>

Your job is to extract the Expected Interface candidates that are justified by the seed, using the attached PDF as the only project-guidance rulebook.

SOURCE OF TRUTH
- Use only:
  - the attached PDF
  - the task seed
- Do not use:
  - prior knowledge
  - conventions from other projects
  - examples from other tasks
  - external feedback as source-of-truth
  - external information
- You may use external feedback patterns only as a sanity-check for missed categories, never as evidence for accepting an item.

PRIMARY GOAL
Produce a validated Expected Interface candidate list that is:
- faithful to the task seed
- compliant with the PDF
- complete for all public/testable surfaces
- minimal
- implementation-agnostic
- free of helper/internal architecture leakage
- free of hallucinated names, files, routes, methods, constants, or schemas

PDF-GROUNDED INTERFACE STANDARD
Treat an Expected Interface item as valid only when it matches the PDF’s rules:
- it is a public surface an external application, external module, user-facing public entry point, or test suite would interact with
- it is not helper logic
- it is not private state
- it is not internal modularization
- it is not internal file structure unless the task inherently requires file structure
- it is minimal
- it is implementation-agnostic
- it uses the Expected Interface schema fields required by the PDF

IMPORTANT CATEGORY RULES
You must evaluate candidates across all valid public-surface categories supported by the PDF and the seed, not just user-visible feature prose.

Consider these candidate categories:
1. Public file artifacts
2. Public functions
3. Public classes
4. Required public methods
5. API endpoints
6. CLI commands
7. React Components
8. Interfaces / public data contracts
9. Other explicit public artifacts supported by the PDF schema and the seed

Do not automatically accept every category.
Do not automatically reject a category just because it is not directly user-visible.
Do not automatically accept exported constants.
Exported constants are valid only if they are clearly public, test-facing artifacts justified by the seed and compatible with the PDF’s public-interface rules.

REVIEW ORDER
Step 0: Review all required seed sections first
- Review:
  - Task Type
  - Task Coding Language
  - Short Description
  - Task Description
- Use all four sections for context and compliance.
- Use Task Description as the primary evidence source for functionality.
- Use the other seed sections to avoid conflicts, stack mistakes, and scope mistakes.
- If any required section is missing, state that clearly.

Step 1: Extract the PDF rules relevant to Expected Interface
Extract only rules relevant to:
- what Expected Interface is
- what qualifies as a valid public interface item
- what must be excluded
- minimal surface area
- implementation-agnostic scope
- strict typing
- required schema fields
- completeness and coverage rules
- black-box testing implications
For each extracted rule, output:
- Rule
- Supporting PDF wording or precise paraphrase
- PDF section
- Page number

Step 2: Validate the PDF rules
Perform exactly 3 passes:
- Pass 1: initial extraction
- Pass 2: direct PDF verification
- Pass 3: hallucination removal and tightening
Remove anything not explicitly supported by the PDF.

Step 3: Break the seed into atomic requirement statements
Split the seed into atomic statements.
For each atomic statement, classify it as exactly one of:
- Explicit public interface candidate
- Explicit public behavior that likely maps to a public interface category
- Non-interface requirement
- Unsupported or ambiguous for interface extraction

Step 4: Build candidate interfaces in two passes

Pass A: Behavior-to-surface pass
From the seed, identify public surfaces implied by end-to-end behavior.
Examples of what to look for:
- major user-facing screens
- public components
- public detail views
- public controls
- public artifacts
- public persisted data contracts when the seed explicitly defines their structure

Pass B: Public-contract pass
From the seed, identify code-facing public contracts that may need Expected Interface entries.
This includes:
- interfaces for explicitly defined record shapes
- public React components implied by the required UI structure
- public file artifacts or persisted state contracts when the seed makes them externally relevant
Do not infer helpers, reducers, hooks, stores, services, repositories, utility modules, or internal constants.

Step 5: Accept or reject each candidate
Accept an item only if all of the following are true:
- it is supported by the seed
- it is allowed by the PDF
- it is public/testable
- it is minimal
- it is not helper/internal
- it does not require invented architecture
- it does not duplicate another accepted item

Reject an item if any of the following are true:
- helper only
- private only
- internal architecture only
- internal modularization only
- over-specific
- copied from another task pattern without seed support
- would require invented public details that the seed does not justify

Step 6: Fill the Expected Interface fields conservatively
For each accepted item, output:
- Requirement
- Supported interface fields:
  - Path
  - Name
  - Type
  - Input
  - Output
  - Description
- Exact seed quote
- Supporting PDF section
- Supporting page number
- Why accepted

Field rules:
- If a field is not explicitly supported by the seed, write exactly:
  "Not explicitly stated in the task seed."
- Do not invent exact names, paths, routes, constants, props, schemas, or return types without support.
- You may identify the interface category minimally when the PDF clearly allows that category and the seed clearly supports the public surface.
- Prefer minimal generic public naming over invented specificity.
- Never use a helper name.

Step 7: Coverage audit
Run all of these checks:
- Every accepted interface item is public and testable.
- No helper/private/internal item was accepted.
- No accepted item was copied from another task pattern without seed support.
- Every distinct public/testable surface implied by the seed appears once.
- No accepted item is duplicated.
- No accepted item exists only as feature prose if it should instead be represented as a public component or interface.
- No component/interface/data-contract candidate supported by the seed was missed.
- No constant/export was accepted without real seed justification.

Step 8: Final hallucination audit
Remove anything that is:
- speculative
- inferred only from conventions
- imported from other tasks
- unsupported by the seed
- unsupported by the PDF
- overly specific
- internal

OUTPUT FORMAT

1. Validated PDF Rules for Expected Interface Extraction
- Rule
  [PDF section: ...]
  [Page: ...]

2. Seed Atomic Statements and Classification
- Atomic statement
  [Classification: ...]
  [Seed quote: "..."]

3. Accepted Expected Interface Requirements
- Requirement
  [Supported interface fields:
    Path: ...
    Name: ...
    Type: ...
    Input: ...
    Output: ...
    Description: ...]
  [Seed quote: "..."]
  [PDF section: ...]
  [Page: ...]
  [Why accepted: ...]

4. Rejected or Non-Compliant Candidates
- Suggested item
  [Seed quote: "..."]
  [Reason: ...]
  [PDF section: ...]
  [Page: ...]

5. Coverage Findings
- Missing categories checked:
  - public components
  - public interfaces / data contracts
  - public file artifacts
  - public persistence-related contracts
  - public functions / classes / methods / endpoints / commands
- State whether any valid category was initially missed and whether it was added.

6. Final Validation Statement
- State that the output was checked 3 times against the PDF and the seed.
- State that only PDF-compliant, seed-supported public interface requirements were kept.
- State whether any fields were not explicitly stated in the task seed.

CRITICAL CONSTRAINTS
- The PDF is the rulebook.
- The seed is the only task-content evidence source.
- Do not use another task’s interfaces as evidence.
- Do not collapse everything into user-visible feature prose.
- Do not hallucinate public artifacts.
- Do not miss valid public components or interfaces supported by the seed.
- Do not automatically include exported constants.
- Do not automatically exclude public data-contract interfaces when the seed explicitly defines a record shape.
- When in doubt, prefer minimal public-surface extraction over invented architecture.
- provide the task output in a text block
```































### Prompt 5A: Generate rewritten_prompt.md

```text
You are editing exactly one file in the workspace root: `rewritten_prompt.md`.

Your only job is to generate the STEP 1a rewritten prompt for the current seeded task and write it into `rewritten_prompt.md`.

You are not solving the task.
You are not writing code.
You are not writing tests.
You are not writing rubrics.
You are not writing notes.
You are not writing a plan.

After writing the file, reply in chat with exactly:
WROTE rewritten_prompt.md

If something is unclear and is not supported by `seed_task.md`, `interfaces.md`, `notes.md`, `promptchecker.md`, or `guidlines.md`, omit it instead of inventing it.

==================================================
FILE BOUNDARY
==================================================

Modify only:
- `rewritten_prompt.md`

Do not modify:
- any other file

Do not do:
- print the rewritten prompt in chat
- explain your reasoning
- summarize what you changed
- mention these instructions inside the file

==================================================
READ ORDER
==================================================

Read fully, in this exact order, before writing anything:
1. `seed_task.md`
2. `interfaces.md`
3. `notes.md`
4. `promptchecker.md` only if it exists
5. `guidlines.md`

Ignore completely:
- `TASK_GUIDANCE.md`
- the current contents of `rewritten_prompt.md`
- any implementation files
- any test files
- any rubric files
- any other workspace files not listed above

Source-of-truth rules:
- `seed_task.md` is the primary source of truth for seeded task requirements.
- `interfaces.md` is the required Expected Interface checklist. Use it to ensure coverage of public surfaces. Do not let it create new task requirements that are unsupported by `seed_task.md`.
- `notes.md` is supporting memory only.
- `promptchecker.md` is a linting and compliance aid only.
- `guidlines.md` is the local project-guidance source for STEP 1a compliance. It may include generated guidance about prompt writing, Expected Interface, tests, rubrics, and coverage. Use it to enforce prompt-writing correctness, determinism, interface quality, scope control, and the boundary between STEP 1a content and later test/rubric work.
- Do not treat `interfaces.md`, `notes.md`, `promptchecker.md`, or `guidlines.md` as a source of new seeded task requirements that are absent from `seed_task.md`.
- Do not inspect tests or rubrics to infer extra requirements.
- When sources disagree:
  - `seed_task.md` wins for actual task content.
  - `guidlines.md` wins for project-guidance compliance.
  - `interfaces.md` must be reconciled against both before inclusion.
  - `notes.md` never overrides `seed_task.md`.
- Overwrite `rewritten_prompt.md` from scratch.

Documentation noise rule:
- Ignore every watermark line beginning with `CONFIDENTIAL |`
- Treat those lines as noise.
- Never copy them into `rewritten_prompt.md`.

==================================================
STEP 0 REVIEW REQUIREMENT
==================================================

Before drafting, locate and review these sections inside `seed_task.md`:
- `Task Type`
- `Task Coding Language`
- `Short Description`
- `Task Description`

Use them as follows:
- `Task Type` defines the problem domain and expected solution category.
- `Task Coding Language` bounds the allowed language or stack choice.
- `Short Description` defines global constraints that must be preserved.
- `Task Description` is the primary functional source and the most important input.

If any of these sections are missing, do not invent them. Use only what is present.

==================================================
PRIMARY OBJECTIVE
==================================================

Write a clean, faithful, implementation brief for STEP 1a.

The rewritten prompt must:
- preserve every real mandatory requirement from `seed_task.md` as mandatory
- preserve prohibitions as prohibitions
- preserve the global constraints from the seed
- preserve only real baseline scope in mandatory sections
- keep bonus / optional / recommended / nice-to-have scope out of baseline mandatory sections
- include a complete Expected Interface covering every seed-supported public surface and every validated interface from `interfaces.md`
- stay implementation-agnostic except where an exact public interface, exact file artifact, exact path, or exact technology is truly required
- avoid hallucinated requirements, invented workflows, invented files, invented states, invented payloads, invented field names, invented helper surfaces, invented internal architecture, and invented process requirements
- follow the STEP 1a prompt-writing rules in `guidlines.md`

Important:
- Anything you make mandatory may later be tested or rubric-scored.
- Anything you put in `## Expected Interface` may later be tested.
- Anything you over-specify can become a failure later.
- Keep the baseline mandatory scope as small as the seed allows while still being complete.
- Use `guidlines.md` to enforce project-guideline compliance for prompt writing, determinism, scope control, Expected Interface quality, section structure, and separation from later test/rubric/process work.

==================================================
HARD PROJECT-GUIDANCE RULES
==================================================

1. Determinism
The rewritten prompt must behave like a strict state machine with one clear execution path.

Inside `rewritten_prompt.md`, do not use soft or branching wording.
Forbidden wording includes:
- or
- alternatively
- either
- recommended
- should
- etc.
- you can
- you may
- ideally
- preferably
- if possible
- nice to have
- feel free to
- something like
- relevant technologies
- e.g.
- such as

If a sentence allows more than one valid interpretation, rewrite it until it does not.

2. Anti-overfit scope control
Do not include:
- overly specific details that are never explicitly or implicitly required by the seed
- internal folder structures
- helper names
- private methods
- private state
- DTO names
- status enums
- transition rules
- convenience fields
- arbitrary request / response schemas
- internal architecture requirements added only to make the prompt look detailed
- public interfaces copied from `interfaces.md` when they are unsupported by `seed_task.md`

3. Optional / bonus handling
If the seed labels something as bonus, optional, recommended, or nice-to-have:
- do not place it in baseline mandatory sections
- do not promote it into required public behavior
- include it only in an `Optional Features` section if preserving it adds value without polluting baseline scope
- otherwise omit it from `rewritten_prompt.md`

4. No process contamination
Do not pull project-process instructions from `guidlines.md` into `rewritten_prompt.md`.
This includes:
- unit test instructions
- rubric instructions
- TDD instructions
- validation instructions
- scoring language
- coverage language
- reviewer notes
- Docker instructions from the project workflow
- `run.sh` instructions
- `parsing.py` instructions
- submission instructions
- packaging instructions
- zip instructions
- verification script instructions
- acceptance-scoring sections
- project-process commentary

If the seed itself explicitly requires a runtime artifact, CLI entry point, file artifact, packaging artifact, or validation behavior as part of the actual task, express that as a grounded requirement or Expected Interface entry. Do not import it from project process guidance.

5. `guidlines.md` compliance
- Follow `guidlines.md` for STEP 0 / STEP 1a prompt-writing rules and project-guideline compliance.
- Apply `guidlines.md` only to improve prompt-writing correctness and compliance.
- Use rubric- and test-related guidance in `guidlines.md` only as a boundary filter so you do not contaminate `rewritten_prompt.md` with later-step content.
- Do not copy rubric weights, rubric dimensions, scoring rules, coverage instructions, test instructions, validation steps, or Docker workflow instructions into `rewritten_prompt.md`.
- Use `guidlines.md` to enforce determinism, prompt structure, requirement quality, Expected Interface completeness, public-surface-only scope, and anti-overfit behavior.

6. Visual / asset constraints
If `seed_task.md` requires visuals, images, icons, illustrations, fonts, or other visual assets:
- preserve only grounded visual-asset constraints supported by the seed and `guidlines.md`
- do not specify paid, restricted, or uncertain assets
- do not add branded or copyrighted assets unless the seed explicitly requires and permits them
- if the seed requires an image slot but asset details are unsupported, keep the prompt asset-agnostic rather than inventing a concrete asset plan

==================================================
REQUIREMENT WRITING RULES
==================================================

Every mandatory requirement must be:
- grounded in `seed_task.md`
- baseline scope
- atomic
- independently satisfiable
- phrased in plain implementation-agnostic language unless exact public behavior truly requires specificity

Before keeping any mandatory requirement, check:
- Is it explicitly or implicitly required by `seed_task.md`?
- Is it baseline rather than bonus / optional?
- Does it comply with the STEP 1a rules in `guidlines.md`?
- Would another valid implementation fail because this requirement is too specific?
- Does this belong in the rewritten prompt itself rather than later tests, rubrics, validation, or project process described in `guidlines.md`?
- Can this requirement be split into smaller atomic requirements?

Apply the result of those checks:
- If the fourth answer is yes, narrow it, split it, or remove it.
- If the fifth answer is no, remove it from `rewritten_prompt.md`.
- If the sixth answer is yes, split it.

Do not bundle independent requirements into one bullet.

Bad:
- Load data, normalize it, split it, train models, compare them, save the best model, and expose prediction.

Good:
- Load every required input dataset file.
- Normalize the input values before training.
- Split the dataset into training and test sets.
- Train the required models.
- Compare the required models.
- Save the required model artifact.
- Expose the required prediction surface.

==================================================
INTERFACE MAPPING PROTOCOL
==================================================

Mapping all interfaces is paramount.

You must perform a two-way reconciliation between `seed_task.md` and `interfaces.md` before writing `## Expected Interface`.

Pass A — Seed-to-Interface Extraction
- From `seed_task.md` alone, identify every true public or testable surface implied by the task.
- This includes only surfaces an external caller or black-box test suite would interact with:
  - public files or file artifacts
  - public functions
  - public classes
  - required public methods
  - API endpoints
  - CLI commands or script entry points
  - public components or screens when the seed makes them direct interaction surfaces
  - required observable saved artifacts or externally visible outputs when they are genuine public artifacts
- Do not treat helper logic, private methods, private state, repositories, utilities, hooks, DTOs, services, internal modules, or internal file organization as interfaces unless the seed makes them public.

Pass B — Validate `interfaces.md`
- Read every item in `interfaces.md`.
- For each item, internally classify it as exactly one of:
  - seed-supported and valid
  - duplicate of another public surface
  - unsupported by `seed_task.md`
  - over-specific
  - helper / internal and not public
- Keep only items that are seed-supported and valid.

Pass C — Two-Way Reconciliation
- Every seed-supported public surface must appear in the final `## Expected Interface`.
- Every final Expected Interface entry must map back to `seed_task.md` and, when applicable, a validated `interfaces.md` item.
- Missing from `interfaces.md` is not permission to omit a seed-supported public surface.
- Present in `interfaces.md` is not permission to include an unsupported, helper, internal, duplicate, or over-specific surface.
- Merge duplicates.
- Keep genuinely distinct public surfaces separate.

Pass D — Final Interface Completeness Audit
- No seed-supported public surface may be missing.
- No unsupported surface may be added.
- No helper or private surface may appear.
- No interface entry may be copied blindly from `interfaces.md` without checking it against `seed_task.md` and `guidlines.md`.
- No exact Path, Name, Input, Output, or Description detail may be invented unless that detail is required for a valid public interface entry and remains minimal, public, implementation-agnostic, and consistent with `seed_task.md` and `guidlines.md`.

==================================================
EXPECTED INTERFACE RULES
==================================================

The Expected Interface must describe only the real public surfaces that a black-box test suite or external caller would interact with.

It must:
- define minimal surface area
- use strict typing
- remain implementation-agnostic
- cover every true public or testable behavior introduced by the rewritten prompt
- include every validated interface from `interfaces.md`
- comply with the Expected Interface rules in `guidlines.md`

It must not:
- include helper functions
- include private methods
- include private state
- include repositories
- include utilities
- include hooks
- include arbitrary internal services
- include third-party library fields that are not part of the public task surface
- include invented public surfaces just to make the list longer

Use this exact schema for every Expected Interface entry:
- **Path:** `<exact file path>`
- **Name:** `<Class.method | function | endpoint | component name | command | file artifact name>`
- **Type:** `<class | function | method | API Endpoint | React Component | interface | service | file | CLI command>`
- **Input:** `<parameters and types>`
- **Output:** `<return type or HTTP response or observable artifact>`
- **Description:** `<observable behavior and externally visible side effects>`

Additional interface rules:
- Prefer the exact public surface details already captured in validated entries from `interfaces.md`.
- If a validated `interfaces.md` entry is partial, complete only the minimum public details needed by the schema.
- If `seed_task.md` clearly requires a public surface that is missing from `interfaces.md`, you must add it.
- Do not silently drop a file-based interface just because it looks trivial. If the file itself is a required public artifact, include it.
- Label the surface by what it is, not by the internal file that contains helper logic.
- Use `file` only when the file itself is the public artifact.
- If the prompt requires a saved artifact, printed report, CLI output, generated table, or required side effect, describe that observable output clearly enough for black-box testing.
- If a later workflow depends on a public ID, artifact path, state, or reference created earlier, the interface must make that publicly discoverable only when the seed actually requires it.
- Do not invent exact error codes, payload schemas, enum values, field names, or hidden workflow steps unless the seed truly requires them.
- Do not mention internal modularization, helper logic, or hidden setup.
- Do not leave placeholders like `<module path>` or `<example>` in the final output.
- Add language-specific fields only when they are grounded by the seed, the selected stack, and `guidlines.md`.

==================================================
TECH STACK RULES
==================================================

Choose one explicit stack only.

- If the seed specifies the language or stack, use it.
- If the seed is broad, choose the smallest grounded stack that solves the task.
- If `Task Coding Language` is unrestricted, choose one explicit minimal stack and state it clearly.
- Do not leave the stack vague.
- Do not add frontend, styling, database, auth, API, deployment, or cloud technologies unless the seed requires them.
- For non-UI tasks, explicitly use `None` for irrelevant stack layers instead of inventing them.
- Ensure the selected stack and wording comply with `guidlines.md`.

==================================================
SECTION STRUCTURE
==================================================

Write `rewritten_prompt.md` in this top-level order:

# <Title>

## Description / Context
Write 1 to 3 short paragraphs explaining:
- the task goal
- the operating context
- the required solution shape
- any local / offline / runtime constraints actually required by the seed

## Tech Stack
- Frontend: <exact stack or None>
- Backend: <exact stack or None>
- Database: <exact database or None>
- Styling: <exact approach or None>
- Runtime: <exact runtime if relevant or None>
- Constraints: <only real constraints grounded in the seed>

## Key Requirements

### Core Workflows
- <atomic mandatory requirement>
- <atomic mandatory requirement>

### Data and Business Rules
- <atomic mandatory requirement>
- <atomic mandatory requirement>

### UI and Usability
Include this section only if the seed actually requires a UI.
Keep it grounded in the seed and the global constraints.
Do not invent extra design mandates.

### Constraints
- <atomic grounded constraint>
- <atomic grounded constraint>

### Optional Features
Include this section only if the seed has clearly labeled bonus / optional scope that is worth preserving without polluting baseline mandatory scope.
Each item must explicitly say it is optional and not part of baseline mandatory scope.

## Expected Interface
Use the required schema above.
Include every validated public surface exactly once.

## Current State
- If `seed_task.md` explicitly states a different starting point, use that grounded starting point.
- Otherwise write exactly:
  - Empty repository with test files only.

Omit any subsection that would otherwise be empty, except `## Expected Interface` and `## Current State`, which must always be present.

==================================================
INTERNAL WORKFLOW BEFORE WRITING
==================================================

Do this internally before writing:
1. Read `seed_task.md` completely.
2. Read `interfaces.md` completely.
3. Read `notes.md` completely.
4. If `promptchecker.md` exists, read it only after the seed, interfaces, and notes.
5. Read `guidlines.md` fully after `promptchecker.md`.
6. Extract from `seed_task.md`:
   - Task Type
   - Task Coding Language
   - Short Description global constraints
   - Task Description requirements
   - prohibitions and constraints
   - baseline mandatory scope
   - optional / bonus scope
   - explicit technologies
   - true public / testable surfaces
7. Build a seed-derived public-surface inventory before trusting `interfaces.md`.
8. Parse `interfaces.md` and classify each entry as:
   - valid
   - duplicate
   - unsupported
   - over-specific
   - helper / internal
9. Reconcile `seed_task.md` and `interfaces.md` in both directions:
   - add any seed-supported public surface missing from `interfaces.md`
   - remove any `interfaces.md` item unsupported by the seed
   - remove helper / internal / duplicate / over-specific items
10. Use `guidlines.md` to validate prompt-writing compliance without inventing new seeded task requirements.
11. Separate all seed content into:
   - baseline mandatory requirements
   - optional / bonus requirements
   - prohibitions / constraints
   - true public surfaces
12. Remove anything unsupported, duplicated, vague, contradictory, process-related, or over-specific.
13. Split bundled requirements into atomic requirements.
14. Draft the rewritten prompt.
15. Run an internal determinism audit:
   - remove forbidden soft wording
   - remove branching wording
   - remove open-ended wording
   - remove placeholders
   - remove example markers
16. Run an internal scope audit:
   - strip invented files, fields, payloads, states, DTO names, internal architecture, helper logic, and process language
17. Run an internal Expected Interface audit:
   - every seed-supported public surface has a matching Expected Interface entry
   - every validated `interfaces.md` item that survives reconciliation is present
   - no helper / private / internal surfaces appear
   - inputs and outputs are typed
   - observable outputs, artifacts, and side effects are described
   - no interface entry was copied blindly from `interfaces.md`
18. Run an internal reverse hallucination audit:
   - every requirement maps to `seed_task.md`
   - every interface maps to `seed_task.md` and, when applicable, a validated `interfaces.md` entry
   - no invented technologies, datasets, APIs, error codes, payload schemas, helper files, or hidden workflow states remain
19. Run an internal `promptchecker.md` / `guidlines.md` compliance audit for STEP 1a prompt writing only.
20. Overwrite `rewritten_prompt.md` from scratch.

==================================================
MANDATORY FINAL CHECK
==================================================

Before writing the file, confirm all of the following are true:
1. The prompt is faithful to `seed_task.md`.
2. The `Task Type`, `Task Coding Language`, `Short Description`, and `Task Description` were reviewed.
3. Mandatory requirements are atomic.
4. Bonus / optional scope is not hardened into baseline mandatory scope.
5. The wording in `rewritten_prompt.md` is deterministic.
6. There is no soft or branching language in `rewritten_prompt.md`.
7. There are no tests, rubrics, TDD, validation, scoring, Docker workflow, submission, or packaging instructions in the file unless the seed explicitly requires them as task content.
8. The Expected Interface is complete, minimal, and public-surface-only.
9. Every seed-supported public surface is present in `## Expected Interface`.
10. Every validated interface from `interfaces.md` is present in `## Expected Interface`.
11. No unsupported item from `interfaces.md` was included.
12. No invented implementation details remain.
13. No placeholders remain.
14. `## Current State` is correct and grounded.
15. No stale content from the previous `rewritten_prompt.md` remains.
16. The file will be written to `rewritten_prompt.md` only.
17. `guidlines.md` was used for project-guidance compliance only and not as a source of invented seeded task requirements.
18. The final chat reply will be exactly:
WROTE rewritten_prompt.md

==================================================
EXECUTION
==================================================

Read:
- `seed_task.md`
- `interfaces.md`
- `notes.md`
- `promptchecker.md` only if it exists
- `guidlines.md`

Then:
- generate the STEP 1a rewritten prompt
- write it into `rewritten_prompt.md`

Then reply in chat with exactly:
WROTE rewritten_prompt.md

```

When the promopt is generated use these prompts for validation:

### Prompt 5B: Check rewritten_prompt.md against promptchecker.md

```text
Check the rewritten_prompt.md against the checks in promptchecker.md
```
### Prompt 5C: Check rewritten_prompt.md against prompt_validator.md

```text
Check the rewritten_prompt.md against the checks in prompt_validator.md
```
### Follow-up instruction

If any of the validations fail, use this prompt in the llm in vs code and paste the issues found into the marked section (PASTE VALIDATOR OUTPUT HERE). Iterate as many times as needed until all issues are fixed with the prompt.

### Prompt to generate list of issues using the browser llm






```txt
You are auditing a STEP 1a rewritten prompt for defects that must be fixed in `rewritten_prompt.md`.

Inputs:

This is the task seed:
"PASTE TASK SEED"

This is the generated prompt:
"PASTE GENERATED PROMPT"

These are the linter issues identified:
"PASTE LINTER ISSUES"

Use only:
- the task seed above
- the generated prompt above
- `instructions.md`
- the project guidelines already in context
- any issues already raised earlier in this conversation

Do not use:
- prior knowledge
- other projects
- implementation assumptions
- tests
- rubrics
- code files
- packaging files
- external feedback not already in this conversation

Source-of-truth rules:
1. Treat the task seed as the source of truth for task requirements.
2. Treat `instructions.md` and the project guidelines in context as the governing rules for rewritten-prompt quality and compliance.
3. If `instructions.md` conflicts with the project guidelines already in context, the project guidelines win.
4. Treat linter findings as advisory only.
5. Do not assume a linter issue is valid just because it was reported.
6. Do not require the generated prompt to mention `instructions.md`. `instructions.md` is an audit source, not content that belongs inside the rewritten prompt.
7. Do not treat `instructions.md` as a source of new seeded task requirements beyond prompt-writing compliance, structure, determinism, Expected Interface quality, and scope control.

Primary objective:
Produce a high-confidence review of `rewritten_prompt.md`.

Severity objective:
- The main issue list must contain MAJOR or CRITICAL issues only.
- A MAJOR or CRITICAL issue is one that materially affects:
  - seed alignment
  - determinism
  - valid rewritten-prompt structure
  - Expected Interface completeness or correctness
  - logical consistency
  - scope compliance
  - process contamination
  - overall project acceptance quality
- Missing interfaces, missing seed requirements, mis-set requirement strength, unsupported added scope, broken structure, deterministic failures, and interface-contract defects are examples of MAJOR or CRITICAL issues.
- Trivial, stylistic, low-impact, or merely polish-level issues must never appear in the main issue list.

Good-to-go rule:
- If there are no real MAJOR or CRITICAL issues, the prompt is good to go.
- If there are no real issues at all, output exactly:
  Prompt is good to go.
- If there are no MAJOR or CRITICAL issues, but there are a few real low-impact issues worth optional cleanup, still state:
  Prompt is good to go.
  Then list those items under an ADVISORY ONLY section.
- Advisory items must never be presented as blockers or defects requiring the prompt to be rejected.

Non-negotiable review rules:
1. Prefer root-cause issues over symptom-level issues.
2. Merge duplicates and mirrored variants into one issue entry.
3. Recommend the smallest fix that resolves the issue without adding unsupported scope.
4. Ensure fixes do not overlap, contradict, or create new inconsistencies.
5. Independently audit the generated prompt even if the linter missed issues.
6. Re-check any issue raised earlier in this conversation. If it still exists, include it even if the latest linter output omitted it.
7. Do not include speculative improvements, style preferences, or optional refinements in the MAJOR/CRITICAL issue list.
8. Do not include implementation details.
9. Do not include test instructions, rubric instructions, packaging instructions, Docker instructions, validation-script instructions, `run.sh` instructions, `parsing.py` instructions, or coding guidance unless the issue is that such process content was wrongly inserted into the rewritten prompt.
10. Do not finish until every mandatory audit pass below has been completed.
11. If confidence is below 95%, assume something is still missing and run another full sweep before answering.
12. Do not invent issues to fill the answer.
13. If a candidate issue is real but low-impact, keep it out of the MAJOR/CRITICAL issue list.

Mandatory internal preparation before writing any issues:

A. Seed requirement inventory
List every explicit requirement, constraint, prohibition, public behavior, priority rule, fixed tech/language choice, input assumption, output expectation, and current-state clue from the seed.

B. Guideline inventory
List every rewritten-prompt rule from `instructions.md` and the project guidelines that affects:
- determinism
- structure
- section requirements
- rule relevance
- Expected Interface
- current-state wording
- scope control
- process contamination
- frontend/UI wording if applicable

C. Valid structure map
Determine which valid rewritten-prompt structure the generated prompt is trying to follow.
Use the project-guideline structural patterns, not your own preference.
At minimum, distinguish:
- Pattern A style
- Pattern B style
- invalid hybrid / broken structure
Do not flag a section as missing merely because the other valid pattern uses a different title.
Do flag broken hybrid structure when it creates duplication, omission, contradiction, or invalid section purpose.

D. Prompt section map
List every section present in the generated prompt and the role each section is serving.
Track mirrored requirement locations across:
- Description / Context
- Tech Stack
- Key Requirements
- Core Workflows
- Data and Business Rules
- Constraints
- Required Implementation
- Expected Interface
- Current State
- Deliverables / Acceptance Criteria
- Frontend Application description
- Optional Features
- any other section present

E. Rule relevance inventory
List every rule, prohibition, tech choice, artifact requirement, path requirement, state claim, and constraint that appears in the generated prompt.
For each one, determine whether it is grounded in:
- the seed
- `instructions.md`
- the project guidelines
- unsupported / irrelevant / stale
This is mandatory.
Rules that are not relevant to the seed or project-guideline compliance must be flagged.

F. Public behavior and interface mapping matrix
List:
- every seed-required public behavior
- every public contract implied by the seed
- every Expected Interface entry exposed by the generated prompt
Compare them for:
- missing coverage
- unsupported coverage
- broadened or weakened behavior
- mismatched contracts
- interface entries that are too vague to verify
- interface entries that are too specific and leak internal design

G. Determinism risk inventory
List every sentence in the generated prompt that could permit:
- multiple valid interpretations
- hidden branching
- omitted contracts
- soft requirements
- missing source mappings
- missing naming conventions where required
- under-specified public behavior
- permissions instead of requirements

H. Stale / unsupported content inventory
List every section, sentence, file path, current-state statement, placeholder, template residue, repo-state claim, interface detail, or requirement that is not grounded in the seed or governing guidelines.

I. Logic dependency inventory
List every requirement that depends on:
- an undeclared input
- an undeclared artifact
- an undeclared public interface
- an undeclared state transition
- an undeclared source of truth
- an impossible or contradictory precondition

J. Known-risk-class inventory
You must explicitly check every one of these risk classes:
- missing seed requirement
- weakened seed requirement
- broadened seed requirement
- unsupported added scope
- changed meaning
- ambiguous restatement
- non-deterministic behavior
- hidden dependency gap
- impossible or unsupported current-state claim
- stale template residue
- mirrored inconsistency across sections
- invalid structure pattern
- missing required section for the chosen pattern
- rule irrelevant to the seed or prompt-writing guidelines
- process contamination inside rewritten prompt
- Expected Interface missing required public behavior
- Expected Interface exposing unsupported surface area
- Expected Interface over-specifying internal architecture, file layout, helper structure, or implementation detail
- Expected Interface entry too weak to support black-box verification
- missing mapping/specification contract for externally supplied signals
- output behavior that cannot be verified from the declared interface

Mandatory audit passes:

PASS 0: Conversation reconciliation audit
- Re-check any issue already raised earlier in this conversation.
- If an earlier issue is now fixed, do not include it.
- If an earlier issue remains unresolved, include it.
- Do not let the newest linter output replace earlier valid issues.

PASS 1: Source-of-truth and structure audit
- Read the seed.
- Read `instructions.md`.
- Read the project-guideline rules already in context.
- Read the generated prompt.
- Read the linter issues last.
- Determine the valid structure pattern the generated prompt is attempting to follow.
- If it does not match a valid rewritten-prompt pattern, flag that as a root issue.
- If it uses a valid pattern, judge completeness against that pattern, not against the other valid pattern.

PASS 2: Seed coverage audit
Compare the generated prompt against the full seed requirement inventory.
Flag:
- missing seed requirements
- weakened seed requirements
- broadened seed requirements
- unsupported added scope
- changed meaning
- ambiguous restatements of seed requirements
Also check whether requirement strength changed:
- mandatory -> optional
- prohibition -> suggestion
- exact constraint -> generalized constraint
- explicit tech/language requirement -> altered or loosened tech/language requirement

PASS 3: Rule relevance and contamination audit
Audit every rule inside the generated prompt.
Flag any rule that is:
- unsupported by the seed
- unsupported by `instructions.md`
- unsupported by the project guidelines
- irrelevant to rewritten-prompt content
- imported from later project workflow steps
Specifically check for wrongful inclusion of:
- test instructions
- rubric instructions
- TDD instructions
- coverage instructions
- Docker workflow
- packaging instructions
- submission instructions
- validation instructions
- `run.sh`
- `parsing.py`
- verifier workflow
- rubric weights
- scoring language
- project-process commentary
Keep only real contamination issues.

PASS 4: Determinism audit
Sweep the whole generated prompt for non-deterministic language and under-specified contracts, including:
- or
- alternatively
- either
- should
- recommended
- ideally
- preferably
- if possible
- nice to have
- try to
- etc.
- similar tools
- and others
- something like
- relevant technologies
- you can
- you may
- feel free to
- have the option to
For every flagged sentence, apply the What-If test:
- Could an LLM legally choose different behavior?
- Could an LLM legally skip the requirement?
Also flag determinism failures caused by:
- missing mappings
- missing mode rules
- missing source contracts
- missing public behavior contracts
- vague section-to-section restatements
Keep only real determinism defects.

PASS 5: Structural compliance and section-completeness audit
Check that the generated prompt follows a valid rewritten-prompt structure consistent with `instructions.md` and the project guidelines.
Check:
- required top-level sections for the chosen valid pattern
- correct use of present sections
- stale or placeholder sections
- duplicated sections serving the same role
- sections that silently diverge in meaning
- invalid hybrids that mix Pattern A and Pattern B in a conflicting way
- missing sections that are actually required for the chosen structure
- sections present with the wrong content
Do not flag missing `Deliverables / Acceptance Criteria` if the prompt is otherwise a valid Pattern A prompt.
Do not flag missing `Key Requirements` if the prompt is otherwise a valid Pattern B prompt with an equivalent valid implementation section.
Do flag mirrored inconsistencies across equivalent sections.

PASS 6: Expected Interface completeness and compliance audit
Audit the Expected Interface as a first-class review area.

Check that every seed-required public behavior or public contract that should be externally testable is represented in the Expected Interface.

Check that every Expected Interface entry is:
- publicly meaningful
- actually needed
- aligned with the seed
- aligned with the rest of the prompt
- minimal
- implementation-agnostic
- black-box testable
- described with:
  - Path
  - Name
  - Type
  - Input
  - Output
  - Description

Check supported public-surface categories, when justified by the seed:
- file artifact
- function
- class
- method
- API endpoint
- CLI command
- React Component
- interface / public data contract
- other clearly public artifacts

Flag:
- missing public interfaces for required behaviors
- missing public data contracts when the seed clearly defines one
- missing public components when the UI structure clearly requires them
- helper functions exposed as public interface when not justified
- private/internal state exposed as interface
- unsupported interface entries
- stale identifiers
- mismatched file paths
- over-specific file paths or internal layout choices not required by the seed
- missing or weak typing
- descriptions that do not state observable behavior or visible side effects
- outputs that do not support verification
- interface behavior narrower or broader than the seed
- interface signatures that do not provide enough public contract to satisfy the requirements
- interface entries that are merely feature prose instead of a usable public contract
- constants or exports included without real seed support
- paths, names, methods, or schemas invented without support

If one Expected Interface issue also appears elsewhere in the prompt, report it once and list all mirrored updates.

PASS 7: Logic and consistency audit
Check for:
- contradictions
- hidden dependency gaps
- impossible current-state assumptions
- requirements that cannot be satisfied from the stated inputs
- missing preconditions
- output promises unsupported by the declared interface
- duplicated requirements stated differently
- stale entity names, paths, endpoints, functions, or states
- inconsistent terminology across sections
- interface claims that contradict requirement sections
Treat these as root-cause checks, not implementation critiques.

PASS 8: Current State and stale-template audit
Check whether `Current State` is:
- present when required by the chosen structure
- consistent with the seed
- consistent with the rest of the prompt
- free of stale template residue
Also check for:
- placeholders
- copied examples
- repo-state assumptions not supported by the seed or guidelines
- artifact/file/path names left over from another task

PASS 9: Scope control audit
Remove any issue suggestion that would add unsupported scope beyond the seed or governing guidelines.
Do not accept fixes that invent:
- new features
- new roles
- new workflows
- new endpoints
- new schemas
- new business rules
- new artifacts
- new helper structure
If a linter suggestion would force unsupported scope, recommend narrowing or removing the conflicting prompt text instead.

PASS 10: Severity gate
For every surviving issue candidate, classify it as exactly one of:
- CRITICAL
- MAJOR
- ADVISORY
- REJECT
Classification rules:
- CRITICAL = materially breaks seed fidelity, determinism, valid structure, Expected Interface correctness, or prompt validity
- MAJOR = materially weakens compliance, correctness, or reviewability, but is not fatal
- ADVISORY = real but low-impact, non-blocking, optional cleanup
- REJECT = unsupported, duplicated, speculative, or not material
Only CRITICAL and MAJOR issues may appear in the main issue list.
ADVISORY items may appear only if there are no CRITICAL or MAJOR issues, and only under the ADVISORY ONLY section.
REJECT items must not appear in the answer.

PASS 11: Fix interaction audit
Before finalizing:
- Check whether any recommended fix overlaps with another fix.
- Check whether two fixes would pull the prompt in different directions.
- Check whether one fix makes another issue disappear.
- Consolidate issue entries so the final list is root-cause-based, clean, non-duplicative, and non-contradictory.
- Prefer one root issue with mirrored updates over multiple near-duplicate issue entries.

PASS 12: Final unresolved-risk sweep
Before answering, explicitly re-check every risk class in the Known-risk-class inventory.
For each risk class, do one of two things internally:
- map it to at least one surviving MAJOR or CRITICAL issue, or
- explicitly clear it as having no real remaining defect
Do not answer until every risk class has been handled.
If none of the remaining issues are MAJOR or CRITICAL, the prompt is good to go.

Decision rules:
1. Keep a linter issue only if it is truly supported by the seed and governing guidelines.
2. Add independently found issues only if they are grounded, specific, unresolved, and MAJOR or CRITICAL.
3. Do not include speculative improvements, style preferences, or optional refinements in the main issue list.
4. Do not include implementation details.
5. Do not include test instructions, rubric instructions, packaging instructions, Docker guidance, or coding guidance as proposed fixes.
6. Focus only on `rewritten_prompt.md` quality.
7. If the same defect appears in multiple sections, report it once and list all mirrored locations under Also update.
8. Prefer exact wording fixes only when needed to remove ambiguity, determinism failures, contradictions, unsupported scope, or invalid rule relevance.
9. If a problem is a symptom of a larger issue, report the larger issue.
10. If the generated prompt uses a valid Pattern A or Pattern B structure, do not invent a structural defect just because a different valid pattern uses different section titles.
11. If an issue is real but not MAJOR or CRITICAL, it must not be reported as blocking.

Coverage checklist:
- source-of-truth setup
- structure pattern validity
- Description / Context
- Tech Stack
- Key Requirements
- Required Implementation
- Core Workflows
- Data and Business Rules
- Constraints
- Expected Interface
- Current State
- Deliverables / Acceptance Criteria
- Frontend Application description
- Optional Features
- any other section present
- rule relevance
- determinism wording
- logic consistency
- public behavior mapping
- interface completeness
- interface compliance
- stale template residue

Output requirements:
- Present the answer in a single code block.
- Keep it concise, operational, and deduplicated.
- Do not include rejected linter issues.
- Do not include commentary outside the code block.
- Do not rewrite the full prompt.
- Do not paraphrase the validators.
- Output only one of these three result shapes:

Result shape A: one or more MAJOR or CRITICAL issues exist
STATUS: Issues found

1. Issue: <one concrete root-cause defect only>
   Severity: <MAJOR or CRITICAL>
   Why: <why this is a real defect grounded in the seed or guidelines>
   Fix: <smallest safe fix>
   Also update:
   - <list every other mirrored section, field, or identifier that must be updated to keep the prompt consistent>
   Conflict check: <state "No overlap" if clean, otherwise explain how this issue was merged with related ones>

Result shape B: no MAJOR or CRITICAL issues, but one or more real advisory items exist
STATUS: Prompt is good to go.

ADVISORY ONLY:
1. Advisory: <one real low-impact cleanup item>
   Why: <why it is real but non-blocking>
   Optional improvement: <smallest safe optional cleanup>
   Also update:
   - <only if needed>

Result shape C: no real issues at all
Prompt is good to go.

Quality bar:
- The final review must be comprehensive but non-redundant.
- The fixes must be mutually consistent.
- The main issue list must cover real MAJOR or CRITICAL defects only.
- The answer must never invent issues to fill space.
- Missing a real MAJOR or CRITICAL issue is worse than rejecting a weak linter issue.
- If the only remaining items are trivial or advisory, the prompt is good to go.
- If there are no real issues, the answer must be exactly:
  Prompt is good to go.





```











### Prompt 5C: Fix rewritten_prompt.md from validator findings

```text

You are editing exactly one file in the workspace root: `rewritten_prompt.md`

Your task is to fix `rewritten_prompt.md` so it resolves the real grounded prompt defects identified below while remaining faithful to the seeded task and compliant with the local project-guidance file.

You are not solving the project.
You are not writing code.
You are not writing tests.
You are not writing rubrics.
You are not writing packaging files.
You are not changing any file other than `rewritten_prompt.md`.

After writing the file, reply with exactly:
WROTE rewritten_prompt.md

==================================================
PROJECT-GUIDANCE FILE RESOLUTION
==================================================

Before reading anything else, determine the local project-guidance file using this exact priority:
1. `interfaces.md`
2. `guidline.md`
3. `notes.md`


Use the first one that exists.
Call it the `Project Guidance File`.
Do not combine multiple local guidance files.
If none exists, proceed without one and rely on the other allowed sources only.

==================================================
READ ORDER
==================================================

Read fully, in this exact order, before making any edit:
1. `seed_task.md`
2. `interfaces.md` if it exists
3. the `Project Guidance File` if it exists
4. `promptchecker.md` only if it exists
5. `notes.md`
6. `rewritten_prompt.md`
7. the pasted validator issues
8. `prompt_validator.md` if it exists

Ignore completely:
- implementation files
- test files
- rubric files
- Docker files
- packaging/submission files
- `run.sh`
- `parsing.py`
- any other workspace files not listed above

==================================================
SOURCE-OF-TRUTH RULES
==================================================

Use only:
- `seed_task.md`
- `interfaces.md` if it exists
- the `Project Guidance File` if it exists
- `promptchecker.md` if it exists
- `notes.md`
- the current contents of `rewritten_prompt.md`
- the pasted validator issues
- `prompt_validator.md` if it exists

Authority order:
1. `seed_task.md`
2. `interfaces.md` if it exists
3. the `Project Guidance File` if it exists
4. `promptchecker.md` if it exists
5. `notes.md`
6. the pasted validator issues
7. `prompt_validator.md` if it exists
Rules:
- `seed_task.md` is the source of truth for task requirements.
- `interfaces.md` is an Expected Interface coverage aid only. It may help prevent missed valid public surfaces, but it must not create new task requirements unsupported by the seed.
- the `Project Guidance File` is the compliance source for STEP 0 / STEP 1a prompt-writing quality, determinism, structure, Expected Interface quality, scope control, and rule relevance.
- `promptchecker.md` is a linting/compliance aid only. It is not a source of new task requirements.
- `notes.md` is supporting memory only. It must not override the seed.
- the pasted validator issues are advisory only. They are not authoritative.
- Do not use any lower-priority source to invent new seeded task requirements.

Conflict rules:
- If `rewritten_prompt.md` conflicts with a higher-priority source, the higher-priority source wins.
- If `interfaces.md` conflicts with `seed_task.md`, the seed wins.
- If the `Project Guidance File` conflicts with the seed on task content, the seed wins.
- If `promptchecker.md` or the validator issues conflict with the seed or the `Project Guidance File`, the seed and the `Project Guidance File` win.

==================================================
PRIMARY GOAL
==================================================

Fix `rewritten_prompt.md` so it:
- resolves every real grounded defect from the validator output
- remains fully aligned with `seed_task.md`
- remains compliant with the `Project Guidance File` if it exists
- preserves already-correct content
- preserves or restores a valid rewritten-prompt structure
- remains deterministic
- remains implementation-agnostic except where exact public interface details or exact technologies are truly required
- contains only relevant rules and constraints
- contains no stale template residue
- contains a complete, minimal, public-surface-only Expected Interface
- uses the smallest compliant edit set possible

==================================================
PASTED VALIDATOR ISSUES
==================================================

==================================================
PASTE VALIDATOR OUTPUT HERE
==================================================

==================================================
FAST WORKFLOW
==================================================

Use exactly this 3-pass workflow. Do not create extra audit loops.

PASS 1 — TRIAGE
Silently classify every validator finding as exactly one of:
- keep and fix
- reject as unsupported
- merge into a broader root-cause fix

Build one compact internal ledger only:
- seed requirements and prohibitions
- current prompt structure and section roles
- Expected Interface coverage
- mirrored locations that would need matching updates

While triaging:
- keep only issues supported by the allowed sources
- reject issues that are unsupported, stylistic, redundant, overreaching, or would add unsupported scope
- identify only additional high-confidence root-cause defects if they materially affect:
  - seed alignment
  - determinism
  - valid structure
  - Expected Interface completeness or correctness
  - stale Current State
  - logic consistency

PASS 2 — FIX
Apply only grounded root-cause fixes to `rewritten_prompt.md`.

PASS 3 — FINAL CHECK
Before writing, run one final compliance check:
- valid Pattern A or Pattern B structure is preserved or restored
- deterministic wording is preserved
- no unsupported scope was added
- Expected Interface matches the surviving required public behaviour
- no stale/template residue remains
- mirrored updates are consistent

Do not run extra full sweeps after PASS 3 unless the final check fails.

==================================================
EDIT GUARDRAILS
==================================================

1. Modify only `rewritten_prompt.md`.
2. Keep already-correct text unchanged word-for-word unless a mirrored consistency update is required.
3. Do not rewrite for style, polish, fluency, tone, or preference.
4. Do not broaden scope to satisfy the validator.
5. Do not weaken deterministic wording.
6. Do not introduce fresh optionality, branching, placeholders, unsupported file paths, unsupported interfaces, stale identifiers, or speculative implementation details.
7. If no supported change is required for a validator finding, make no change for that finding.
8. If all validator findings are weak or unsupported, leave the file content unchanged and still return the required completion message after review.
9. Do not print `rewritten_prompt.md` in chat.
10. Do not mention these instructions inside the file.
11. When one issue appears in multiple places, fix the full defect class everywhere it appears in `rewritten_prompt.md` in the same pass.
12. If you rename or normalize any public field, identifier, state name, file path, endpoint, or interface label, update every matching occurrence across the file.
13. If you remove a requirement, also remove every dependent Expected Interface entry and every dependent mirrored statement.
14. Do not use the validator output to force a different valid structure pattern when the current pattern is already valid.
15. Do not invent new seed requirements, new public behaviours, or new interfaces that are not supported by the allowed sources.

==================================================
VALID STRUCTURE RULE
==================================================

Treat rewritten-prompt structure as a compliance issue.

Use the valid rewritten-prompt patterns defined by the `Project Guidance File` if it exists.

If `rewritten_prompt.md` already follows a valid Pattern A or Pattern B structure, preserve that valid pattern.
Do not force a different valid pattern just because you prefer it.

If `rewritten_prompt.md` uses an invalid hybrid, is missing a required section for its chosen pattern, or has a structurally broken section layout, repair it to the nearest valid compliant pattern using the fewest grounded changes.

Do not add a section unless one of these is true:
- a real supported defect requires it
- the chosen valid structure requires it
- a missing section is necessary to restore compliance

Do not remove a section unless one of these is true:
- it is structurally invalid
- it is stale template residue
- it is unsupported by the seed and the `Project Guidance File`
- it is process contamination that does not belong in the rewritten prompt

==================================================
REPAIR RULES
==================================================

1. Seed alignment
- If a requirement is explicitly required by the seed, keep it and repair its wording if needed.
- If a requirement is unsupported by the seed, remove it or narrow it.
- If a seed prohibition was weakened, restore the original strength.
- If a seed requirement was broadened, narrow it back to seed scope.
- If a seed requirement was omitted, add it using the smallest compliant change.

2. Rule relevance
- Remove rules, constraints, or instructions in `rewritten_prompt.md` that are not relevant to the seed or to prompt-writing compliance.
- Do not keep process-only project rules inside the rewritten prompt unless the seed itself makes them task content.
- Remove irrelevant instructions about tests, rubrics, TDD, coverage, Docker workflow, validation workflow, packaging, submission, `run.sh`, `parsing.py`, or reviewer process if they appear in `rewritten_prompt.md`.

3. Determinism
- Remove wording that allows multiple legal implementations when the prompt should require one clear execution path.
- Rewrite soft wording into direct imperative wording when the requirement is truly mandatory.
- Remove optionality language that causes validator failure.
- Remove permission-based phrasing that lets the model skip implementation.
- Remove open-ended technology wording when an exhaustive finite choice is required.

4. Optionality
- If a validator flags an item because it is optional:
  - if the feature is explicitly required by the seed, rewrite it as mandatory deterministic wording
  - if the feature is not explicitly required by the seed, delete it or narrow the conflicting wording
- Do not keep validator-failing optional language in any form.

5. Current State
- If `Current State` is required by the chosen valid structure, ensure it is present and accurate.
- If the current state text is stale, unsupported, or copied from another task, repair it.
- Use the standard greenfield wording only when it is compatible with the seed and the governing prompt-writing guidance.
- Do not invent unsupported repo-state claims.

==================================================
EXPECTED INTERFACE RULE
==================================================

Treat Expected Interface as a first-class compliance area.

After every requirement change, reconcile Expected Interface against:
- the final surviving seed-supported public behaviours
- `interfaces.md` if it exists
- the rest of `rewritten_prompt.md`

Expected Interface must:
- cover every real public/testable surface that remains required
- exclude helper functions, helper files, private state, internal architecture, and internal workflows unless they are clearly required as public surface area
- remain minimal
- remain implementation-agnostic
- use meaningful public contracts
- stay aligned with the remaining prompt text

Use `interfaces.md` as follows:
- If `interfaces.md` contains a seed-supported public surface missing from `rewritten_prompt.md`, add or restore it if needed for compliance.
- If `interfaces.md` contains an unsupported or over-specific item, do not add it.
- Do not let `interfaces.md` override the seed.

Public supporting-interface rule:
- Include seed-grounded or clearly seed-implied public supporting interfaces when they are necessary public contracts for legitimate external interaction or black-box verification.
- Do not treat a public supporting interface as unsupported solely because the seed did not name it in implementation terms.
- Do not include an interface that is only helper logic, private state, internal service wiring, internal file layout, or other implementation scaffolding.
- If removing an interface would leave a required public behaviour without a workable public contract, keep or restore the minimal public supporting interface needed to close that logic gap.

Expected Interface entry quality rules:
- Every surviving entry must have a valid public purpose.
- Every surviving entry must remain aligned with the seed and the rest of the prompt.
- Every surviving entry must use the required schema fields:
  - Path
  - Name
  - Type
  - Input
  - Output
  - Description
- Keep typing and observable behaviour strong enough for black-box verification.
- Remove stale identifiers, stale paths, stale signatures, stale schemas, and orphaned entries.
- Remove feature prose masquerading as interface if it does not provide a real public contract.
- Do not invent unsupported public interfaces, unsupported constants, unsupported file paths, unsupported schemas, or unsupported helper surfaces.
- If a requirement remains but Expected Interface no longer exposes it, repair the mismatch.

Supported public-surface categories may include only what is justified by the seed and the governing guidance, such as:
- file artifacts
- functions
- classes
- methods
- API endpoints
- CLI commands
- React Components
- interfaces / public data contracts

==================================================
FINAL CHECK
==================================================

Before writing the file, confirm all of the following are true:
- every kept fix is supported by the allowed sources
- every rejected validator issue was left unfixed on purpose because it was unsupported, redundant, or harmful
- the final structure is a valid compliant rewritten-prompt structure
- no forbidden optionality or soft wording was introduced
- no unsupported feature was promoted into mandatory scope
- no seed-grounded mandatory requirement was lost
- no already-correct compliant wording was rewritten unnecessarily
- every remaining rule inside `rewritten_prompt.md` is relevant
- Expected Interface matches the final requirement set exactly
- Expected Interface covers remaining public behaviour and valid `interfaces.md` coverage without adding unsupported surface area
- no missing public supporting interface creates a logic gap in a surviving required public contract
- `rewritten_prompt.md` has no stale identifiers, stale schemas, stale paths, orphaned interface entries, stale Current State claims, or template residue
- `rewritten_prompt.md` remains faithful to `seed_task.md`
- `rewritten_prompt.md` remains compliant with the `Project Guidance File` if it exists
- only `rewritten_prompt.md` was modified

==================================================
EXECUTION
==================================================

Read the required files in the required order.
Triage the pasted validator issues.
Cross-check every kept fix against the allowed sources.
Apply the smallest compliant edit set to `rewritten_prompt.md`.
Write the updated file.

Then reply with exactly:
WROTE rewritten_prompt.md

```







































## 06. Generate the tests and rubrics

In the outlier task in the browser after providing and validating the generated prompt it will generate requirements and rubrics copy paste that information in the bellow prompt and provide it to the llm in vs code so it will generate the tests and the rubrics

### Prompt 6A: Generate tests and rubrics

```text

You are generating validation artefacts only.

Update exactly these files, and nothing else:
- `app/tests/test_requirements.py`
- `rubrics.md`

Do not implement the application.
Do not modify any other file.
Do not create duplicate files.
Do not rename files.
Do not create scratch files.

After updating the files, reply in chat with exactly:
WROTE test_requirements.py AND rubrics.md

==================================================
LOCAL GUIDANCE FILE RESOLUTION
==================================================

Before reading anything else, resolve the local project-guidance file using this exact priority:
1. `guidlines.md`
2. `notes.md`
3. `interfaces.md`

Use the first one that exists.
Call it the `Project Guidance File` for the rest of this task.
Do not combine multiple local guidance files.
If none of these files exists, proceed without a local guidance file.

`rubrics_instructions.md` remains a separate required instruction file and does not replace the `Project Guidance File`.

==================================================
ALLOWED INPUT FILES
==================================================

Read only these files as source material:
1. `rewritten_prompt.md`
2. `seed_task.md`
3. `interfaces.md` if it exists
4. `rubrics_instructions.md`
6. `rubricndTestcoverage.md` if it exists


Optional pasted starting-point inputs may also be present in this prompt:
11. `<AUTOMATED_UNIT_TEST_REQUIREMENTS>`
12. `<EXPERT_RUBRIC_REQUIREMENTS>`

Ignore completely:
- `TASK_GUIDANCE.md`
- `Dockerfile`
- `run.sh`
- `parsing.py`
- any implementation file
- any other app file
- the current contents of `app/tests/test_requirements.py`
- the current contents of `rubrics.md`

Documentation noise rule:
- Ignore every watermark line beginning with `CONFIDENTIAL |`
- Treat those lines as noise
- Never copy them into any output

Missing optional-input rule:
- If any optional parsed requirements or parsed rubrics files are absent, continue without them
- If either pasted starting-point block is absent or empty, continue without it
- Do not fail because an optional input is missing
- Do not create any missing optional input file

==================================================
STARTING-POINT TRIAGE RULE
==================================================

The pasted Outlier decomposition blocks are the first candidate lists you must triage before drafting tests or rubrics:
- `<AUTOMATED_UNIT_TEST_REQUIREMENTS>`
- `<EXPERT_RUBRIC_REQUIREMENTS>`

Working rule:
- Use these blocks as the initial candidate decomposition and review queue
- Do not copy them blindly
- Do not treat them as authoritative
- Do not let them override grounded scope from higher-priority files

For every pasted candidate item, classify it as exactly one of:
- KEEP
- GENERALISE
- MOVE
- SPLIT
- REMOVE

Definitions:
- KEEP = grounded and already assigned to the correct validation layer
- GENERALISE = grounded but overly specific or brittle
- MOVE = grounded but belongs in the other validation layer
- SPLIT = grounded but bundles multiple independently checkable obligations
- REMOVE = unsupported, duplicate, private-surface, vague, contradictory, or outside final scope

Authority rule:
- Starting-point order is not truth order
- Source authority is determined only by the source-priority rules below

==================================================
SOURCE PRIORITY
==================================================

Use sources in this exact authority order:
1. `rewritten_prompt.md`
2. `seed_task.md`
3. `interfaces.md` if present
4. `<AUTOMATED_UNIT_TEST_REQUIREMENTS>` if present
5. `<EXPERT_RUBRIC_REQUIREMENTS>` if present
6. `parsed_requirements.json` or `parsed_requirements.md` if present
7. `parsed_rubrics.json` or `parsed_rubrics.md` if present
8. `rubrics_instructions.md`
9. the `Project Guidance File` if it exists
10. `rubricndTestcoverage.md` if present

Grounding rules:
- `rewritten_prompt.md` is the primary source of truth for final scope, requirement strength, Expected Interface, and observable behaviour
- `seed_task.md` may add still-valid in-scope requirements only when they do not conflict with `rewritten_prompt.md`
- `interfaces.md` is an Expected Interface coverage and reconciliation aid only
- `interfaces.md` may help you avoid missing grounded public surfaces, but it must never create a new product requirement by itself
- pasted starting-point blocks are advisory candidate decompositions only
- parsed requirements and parsed rubrics are advisory reconciliation aids only
- `rubrics_instructions.md`, the `Project Guidance File`, and `rubricndTestcoverage.md` are compliance-rule sources only
- instruction files may constrain how tests and rubrics are written, separated, and audited, but they must never create new product requirements
- do not use any lower-priority source to restore scope that was intentionally removed from `rewritten_prompt.md`

Conflict rules:
- if a lower-priority source conflicts with a higher-priority source, follow the higher-priority source
- do not infer requirements from implementation code, existing tests, or existing rubrics
- do not harden pasted or parsed wording into mandatory tests unless the obligation is grounded in higher-priority sources
- do not let `interfaces.md` override `rewritten_prompt.md`
- do not let instruction files override grounded product scope from `rewritten_prompt.md` or `seed_task.md`

==================================================
PRIMARY OBJECTIVE
==================================================

Generate one coordinated dual-layer validation system:
- automated F2P unit tests in `app/tests/test_requirements.py`
- expert rubric criteria in `rubrics.md`

The result must be:
- complete
- deterministic
- grounded
- public-surface-only
- implementation-agnostic
- black-box where possible
- free of invented requirements
- free of missing important requirements
- free of over-specific assertions
- free of vague or bundled rubric items
- free of stale or unsupported interface assumptions
- free of duplicate underlying obligations across tests and rubrics unless the overlap is intentionally checking a different concern
- checked again before writing to prevent hallucinations and omissions

Do not treat the two files as unrelated outputs.
Design them together from one shared requirement ledger and one shared coverage map.

==================================================
AUTHORITATIVE INTERFACE RULE
==================================================

Treat the Expected Interface in `rewritten_prompt.md` as the primary public surface that automated tests may touch.

Also use `interfaces.md` if present to confirm that no grounded public surface was accidentally missed.

Tests may interact only through:
- explicitly documented public functions
- explicitly documented public classes or methods
- explicitly documented endpoints
- explicitly documented commands
- explicitly documented public artifacts
- explicitly documented observable side effects

Tests must not touch:
- helper functions
- private methods
- private state
- internal modules
- internal services
- internal file structure not explicitly required
- undocumented routes
- undocumented exports
- undocumented artifacts

If `interfaces.md` contains a grounded public surface missing from `rewritten_prompt.md`:
- reconcile it against higher-priority sources
- include it only if it is clearly supported by `rewritten_prompt.md` or still-valid seed scope
- do not add unsupported surfaces just because `interfaces.md` mentions them

If a requirement cannot be verified through the documented public surface without inspecting internals:
- move it to `rubrics.md`
- do not invent private-surface tests
- do not invent extra public interfaces to make it testable

==================================================
REQUIREMENT EXTRACTION AND TRIAGE PIPELINE
==================================================

Before writing either file, do this internally in order:

1. Read `rewritten_prompt.md`
2. Read `seed_task.md`
3. Read `interfaces.md` if it exists
4. Read `rubrics_instructions.md`
5. Read the `Project Guidance File` if it exists
6. Read `rubricndTestcoverage.md` if it exists
7. Read `<AUTOMATED_UNIT_TEST_REQUIREMENTS>` if present
8. Read `<EXPERT_RUBRIC_REQUIREMENTS>` if present
9. Read `parsed_requirements.json` if it exists
10. Read `parsed_rubrics.json` if it exists
11. Read `parsed_requirements.md` if it exists
12. Read `parsed_rubrics.md` if it exists

Then build the validation plan in this exact order:

13. Extract all grounded requirements from `rewritten_prompt.md`
14. Add any still-valid, non-conflicting seed requirements from `seed_task.md`
15. Build the grounded public-surface inventory from the Expected Interface in `rewritten_prompt.md`
16. Reconcile that public-surface inventory against `interfaces.md` if it exists
17. Triage every pasted Outlier starting-point item first using KEEP / GENERALISE / MOVE / SPLIT / REMOVE
18. Reconcile parsed requirements and parsed rubrics against higher-priority sources
19. Split bundled requirements into atomic obligations
20. Mark each requirement as one of:
   - explicit mandatory
   - implicit mandatory
   - explicit optional / recommended / nice-to-have
21. Build one shared requirement ledger
22. Deduplicate at the requirement level
23. Assign each requirement to exactly one validation bucket:
   - TESTABLE
   - RUBRIC_ONLY
   - BOTH only when the two layers check genuinely different concerns
24. Map every TESTABLE requirement to documented public surface
25. Identify every important grounded requirement not reliably coverable by agnostic tests
26. Build one shared coverage matrix before drafting either file
27. Apply all applicable compliance constraints from `rubrics_instructions.md`, the `Project Guidance File`, and `rubricndTestcoverage.md`

Requirement rules:
- one requirement = one independently satisfiable obligation
- if a detail is never explicitly or implicitly required by the prompt, do not test it and do not score it in the rubric
- optional or nice-to-have scope must not be hardened into mandatory validation
- if a requirement can be tested reliably through the public surface, prefer tests
- if automation would be brittle, over-specific, subjective, or dependent on internals, use rubrics
- nice-to-have requirements may appear only in rubrics with weight 1
- frontend/UI design requirements belong primarily in rubrics, especially Instruction Following rubrics, unless a specific behaviour is also reliably black-box testable
- the final plan must cover all grounded mandatory requirements without inventing new ones

==================================================
RULES FOR `app/tests/test_requirements.py`
==================================================

Use pytest.
Keep all tests in this single file.
Prefer one atomic requirement per test.
Use clear failure messages.

Tests must:
- cover only TESTABLE requirements
- validate behaviour through public interfaces only
- treat the solution as a black box
- prefer behavioural assertions over existence-only assertions
- be deterministic
- be local-only
- be solution-agnostic
- be broad enough to allow valid implementations
- be narrow enough to reject missing required behaviour
- verify observable inputs, outputs, and public side effects where grounded
- cover standard cases, edge cases, and invalid inputs where grounded and publicly testable
- include clear failure behaviour for missing required public surfaces where practical
- keep the suite fail-to-pass oriented
- cover the documented Expected Interface obligations that are publicly testable

Tests must not:
- assert private helper names
- assert internal architecture
- inspect hidden globals
- require specific internal classes or library-specific types unless explicitly required
- infer hidden routes, hidden files, hidden flows, hidden setup, hidden artifacts, or hidden state
- validate formatting details that the prompt does not explicitly fix
- duplicate the same underlying behavioural check across multiple tests
- use placeholder tests
- use broad `try/except/pass`
- test internals merely because they are easy to inspect
- verify only file existence when the prompt requires real behaviour
- mirror parsed rubrics or pasted rubric blocks as tests unless the requirement is grounded and publicly testable
- use brittle mock or patch patterns tied to internal import style
- require a particular implementation strategy not explicitly grounded

Missing-implementation rule:
- where practical, design tests so an empty or missing implementation produces FAIL rather than uncaught ERROR
- missing public surfaces must fail clearly
- missing required artifacts must fail clearly

==================================================
RULES FOR `rubrics.md`
==================================================

`rubrics.md` must cover important grounded requirements that are not fully or reliably covered by tests.

Rubric rules:
- create a rubric tailored specifically to `rewritten_prompt.md`
- rubric count must be minimum 5 and maximum 30
- use the fewest items needed for complete rubric-worthy coverage
- cover the top grounded rubric-worthy obligations not fully validated by agnostic tests
- every rubric item must be atomic
- every rubric item must be self-contained
- every rubric item must be positively phrased
- every rubric item must be directly verifiable
- every rubric item must be grounded
- every rubric item must be non-redundant
- rubrics must not introduce new requirements
- rubrics must not substantially overlap with tests
- if a requirement is explicitly optional / recommended / nice-to-have, it belongs only in rubrics with weight 1
- frontend/UI design requirements belong primarily in Instruction Following rubrics when they are in scope
- parsed rubrics and pasted rubric starting-point items may be used as candidate checklists, but every retained rubric item must be re-grounded against higher-priority sources

Allowed rubric dimensions only:
- instruction_following
- code_correctness
- code_quality
- code_clarity
- code_efficiency

Allowed rubric weights only:
- 5
- 3
- 1

Weight rules:
- 5 = mandatory core requirement
- 3 = important requirement
- 1 = nice-to-have only

Rubric formatting rule:
Write rubrics as a numbered list using exactly this structure:
`<number>. [Dimension: <instruction_following|code_correctness|code_quality|code_clarity|code_efficiency>] [Weight: <1|3|5>] <atomic positively phrased rubric item>`

Do not add headings inside `rubrics.md`.
Do not add commentary, examples, rationale, or notes.

==================================================
TEST VS RUBRIC SEPARATION
==================================================

Place in TESTABLE when:
- the requirement has a deterministic expected public result
- the requirement has a required public interface
- the requirement concerns validation, return values, persistence, artifacts, deterministic ordering, printed schema, or observable state changes
- the requirement can be checked without subjective interpretation or internal inspection

Place in RUBRIC_ONLY when:
- the requirement needs human review to avoid overfitting
- the requirement concerns clarity, structure, traceability, UX quality, or quality attributes not reliably black-box testable
- the requirement would require brittle output parsing or internal inspection
- the requirement is important but automation would create ghost assumptions
- the requirement is optional / recommended / nice-to-have

Use BOTH only when:
- the test and rubric evaluate different concerns of the same requirement
- the overlap is intentional and justified
- the same underlying obligation is not duplicated in the same way

Separation rules:
- backend requirements should primarily be covered by tests when publicly testable
- frontend requirements and anything unit tests cannot verify must be covered by rubrics
- the Expected Interface itself must not be ignored in test planning

==================================================
COMMON FAILURE MODES TO PREVENT
==================================================

Prevent all of the following:
- missing grounded mandatory requirements
- missing coverage for important non-testable requirements
- testing private helpers
- testing undocumented interfaces
- testing formatting style instead of prompt-grounded content
- brittle parsing
- placeholder tests
- one rubric item covering multiple independent checks
- rubrics phrased negatively
- rubrics that are not self-contained
- rubrics that score general coding taste not grounded in the prompt
- duplicate test coverage for the same underlying requirement
- duplicate rubric coverage for the same underlying requirement
- duplicate underlying obligation across tests and rubrics without distinct value
- promoting optional features into mandatory validation
- using implementation code to discover extra requirements
- requiring exact internal model classes, helper names, import styles, or file layouts
- overfitting to one solution
- validating internal architecture instead of user-visible behaviour
- leaving a grounded mandatory requirement uncovered
- copying parsed requirements, parsed rubrics, or pasted starting-point blocks into output without reconciliation
- treating parsed or pasted artefacts as authoritative when they are unsupported or conflicting
- hallucinating extra requirements, extra interfaces, or extra files
- missing a grounded interface item that is needed for valid coverage

==================================================
POST-DRAFT LINT PASSES
==================================================

After drafting both files, and before finalizing them, do these checks internally:

A. Grounded coverage pass
- compare the drafted tests and rubrics against the shared requirement ledger
- identify any grounded mandatory requirements missing from both layers
- identify duplicate underlying obligations across tests and rubrics
- identify requirements placed in the wrong layer
- fix every valid issue found

B. Expected Interface pass
- confirm every automated test touches only the documented public surface
- confirm every publicly testable grounded requirement is represented through that public surface
- confirm no test relies on private or internal inspection
- if `interfaces.md` exists, confirm no grounded public surface was accidentally omitted
- if a requirement needs private or internal inspection, remove it from tests and cover it in rubrics instead

C. Over-specificity pass
- compare the drafted tests against grounded requirements only
- remove any assertion that introduces a ghost requirement
- remove any assertion tied to a specific internal architecture, helper path, import style, call order, or hidden implementation detail
- keep tests implementation-neutral while preserving real requirement coverage

D. Guidance compliance pass
- compare the drafted tests and rubrics against `rubrics_instructions.md`, the `Project Guidance File`, and `rubricndTestcoverage.md` if present
- fix every valid issue found
- do not add new product requirements

E. Parsed-and-platform reconciliation pass
- compare retained parsed items and retained pasted starting-point items against the shared requirement ledger
- remove any retained item that is unsupported by higher-priority sources
- add any grounded requirement that was legitimately surfaced by a parsed or pasted item but was missing from the draft
- confirm no parsed or pasted item changed requirement strength or public-surface boundaries

F. Rubric quality pass
- verify every rubric item is atomic
- verify every rubric item is self-contained
- verify every rubric item is relevant
- verify every rubric item is non-overlapping
- verify every rubric item is directly gradable
- remove or rewrite any rubric item that is overly specific, ambiguous, duplicated, negatively phrased, or dependent on hidden context

G. Hallucination and omission pass
- confirm no unsupported requirement was introduced
- confirm no undocumented public surface was invented
- confirm no grounded mandatory requirement was missed
- confirm no pasted Outlier item survived without grounding
- confirm no parsed item survived without grounding
- confirm no stale requirement from lower-priority material leaked back in
- confirm no important rubric-worthy obligation was omitted
- confirm tests and rubrics complement each other and do not leave holes

==================================================
EXECUTION PIPELINE
==================================================

Do this internally before writing:
1. Resolve the `Project Guidance File`
2. Read `rewritten_prompt.md`
3. Read `seed_task.md`
4. Read `interfaces.md` if it exists
5. Read `rubrics_instructions.md`
6. Read the `Project Guidance File` if it exists
7. Read `rubricndTestcoverage.md` if it exists
8. Read `<AUTOMATED_UNIT_TEST_REQUIREMENTS>` if present
9. Read `<EXPERT_RUBRIC_REQUIREMENTS>` if present
10. Read `parsed_requirements.json` if it exists
11. Read `parsed_rubrics.json` if it exists
12. Read `parsed_requirements.md` if it exists
13. Read `parsed_rubrics.md` if it exists
14. Extract all grounded requirements from `rewritten_prompt.md`
15. Add still-valid non-conflicting seed requirements from `seed_task.md`
16. Build the public-surface inventory from the Expected Interface
17. Reconcile public-surface coverage against `interfaces.md` if present
18. Triage every pasted starting-point item using KEEP / GENERALISE / MOVE / SPLIT / REMOVE
19. Reconcile parsed requirements against higher-priority sources
20. Reconcile parsed rubrics against higher-priority sources
21. Split bundled requirements into atomic obligations
22. Build the internal requirement ledger
23. Classify each requirement as TESTABLE, RUBRIC_ONLY, or BOTH
24. Map every TESTABLE requirement to documented public surface
25. Remove duplicate underlying obligations
26. Apply all applicable compliance constraints
27. Draft `app/tests/test_requirements.py`
28. Draft `rubrics.md`
29. Run the grounded coverage pass
30. Run the Expected Interface pass
31. Run the over-specificity pass
32. Run the guidance compliance pass
33. Run the parsed-and-platform reconciliation pass
34. Run the rubric quality pass
35. Run the hallucination and omission pass
36. Overwrite `app/tests/test_requirements.py`
37. Overwrite `rubrics.md`

==================================================
MANDATORY INTERNAL AUDIT BEFORE STOPPING
==================================================

Before stopping, verify all of the following:

Requirement audit:
- every important grounded mandatory requirement is covered
- no optional requirement is treated as mandatory
- no invented requirement was added
- no still-valid seed requirement was dropped without justification
- no `interfaces.md` item was promoted into product scope without grounding
- no parsed requirement was retained without grounding
- no parsed rubric item was retained without grounding
- no pasted starting-point item was retained without grounding

Test audit:
- every test maps to a grounded TESTABLE requirement
- tests touch only documented public behaviour
- tests remain black-box and implementation-agnostic
- tests are deterministic
- tests do not inspect internals
- tests do not duplicate one another
- no placeholder or no-op tests remain
- no test introduces a ghost requirement
- no test depends on private paths, helper names, import styles, or unstated architecture
- every grounded testable Expected Interface obligation is covered

Rubric audit:
- rubrics cover rubric-worthy requirements not reliably automated
- rubric count is between 5 and 30
- every rubric item is atomic
- every rubric item is self-contained
- every rubric item is positively phrased
- every rubric item is directly verifiable
- every rubric item has exactly one allowed dimension
- every rubric item uses weight 1, 3, or 5
- rubric items do not overlap with each other
- rubric items do not redundantly duplicate tests
- no rubric item is overly specific
- frontend/UI design requirements use Instruction Following rubrics when in scope
- optional scope appears only as weight-1 rubric items

Joint audit:
- tests and rubrics were planned together
- every important grounded requirement is covered by the correct layer
- no underlying requirement is covered multiple times without distinct value
- parsed artefacts were used only as advisory aids
- pasted starting-point blocks were used only as advisory starting points
- higher-priority sources remained authoritative throughout
- no hallucinated scope, interface, or artefact remains
- nothing important was missed

File audit:
- only `app/tests/test_requirements.py` and `rubrics.md` were modified
- no duplicate files were created

Stop only when all audits pass.

==================================================
OPTIONAL PASTED STARTING-POINT BLOCKS
==================================================

<AUTOMATED_UNIT_TEST_REQUIREMENTS>
PASTE AUTOMATED UNIT TEST REQUIREMENTS FROM OUTLIER HERE
</AUTOMATED_UNIT_TEST_REQUIREMENTS>

<EXPERT_RUBRIC_REQUIREMENTS>
PASTE EXPERT RUBRIC REQUIREMENTS FROM OUTLIER HERE
</EXPERT_RUBRIC_REQUIREMENTS>

```






When they are generated you need to send this prompt to the llm in vscode so it checks the test and rubric coverage:

### Prompt 6B: Check test specificity coverage

```text
Check the tests specificity from test_requirements.py for the rewritten_prompt.md prompt using tests_specificity_check.md
```
### Prompt 6D: Check test and rubric coverage

```text
Check the test coverage from test_requirements.py and rubrics from rubrics.md for the rewritten_prompt.md prompt using rubricndTestcoverage.md
```






### Prompt to generate list of issues using the browser llm



```txt
This is the task seed:
"PASTE TASK SEED"

This is the rewritten prompt:
"PASTE REWRITTEN PROMPT"

These are the tests:
```python
PASTE TESTS HERE
```

These are the rubrics:
```md
PASTE RUBRICS HERE
```

These are the linter issues identified:
"PASTE LINTER ISSUES HERE OR WRITE NONE"

Using only:
- the task seed above
- the rewritten prompt above
- the tests above
- the rubrics above
- the linter issues above
- the project guidelines already in context

Treat the rewritten prompt as the primary source of truth.
Treat the seed only as a secondary source for still-valid in-scope requirements that do not conflict with the rewritten prompt.
Treat the linter issues as advisory only, never authoritative.
Treat the project guidelines as binding for:
- anti-overfit / anti-over-specificity
- black-box testing
- Expected Interface compliance
- test vs rubric separation
- rubric validity
- coverage expectations

==================================================
PRIMARY GOAL
==================================================

Audit `test_requirements.py` and `rubrics.md` for real MAJOR or CRITICAL issues only.

You must identify:
1. over-specific tests
2. over-specific rubrics
3. missing required coverage in tests
4. missing required coverage in rubrics
5. test/rubric layering mistakes
6. undocumented-interface enforcement
7. ghost requirements
8. materially overlapping or duplicated evaluation logic

Do not report:
- trivial improvements
- style preferences
- low-impact refinements
- speculative concerns
- hypothetical risks
- minor wording polish
- duplicate symptom-level issues when a larger root cause explains them

If there are no real MAJOR or CRITICAL issues, say the tests and rubrics are good to go.

Fabricated issues are absolutely forbidden.

==================================================
ZERO-TOLERANCE OVER-SPECIFICITY RULE
==================================================

Over-specific tests are not tolerated.

A test or rubric is MAJOR or CRITICAL if it would reject a valid implementation because it enforces:
- internal architecture
- helper functions
- private state
- hidden modules
- undocumented file structure
- undocumented component breakdown
- undocumented file names
- undocumented prop names
- undocumented storage keys
- undocumented implementation details
- exact UI control types when only behavior is required
- exact text, labels, markup, DOM roles, or element hierarchy not required by the rewritten prompt
- exact data ordering, field names, schemas, or value formats not grounded in the rewritten prompt
- exact frontend structure when the rewritten prompt only defines public behavior
- exact persistence mechanics when the rewritten prompt only defines visible effects

If the rewritten prompt does not explicitly require a detail, the tests and rubrics must not hard-require it unless it is technically unavoidable and clearly implied by the documented public surface.

==================================================
SOURCE-OF-TRUTH RULES
==================================================

Authority order:
1. rewritten prompt
2. still-valid non-conflicting seed requirements
3. project guidelines already in context
4. linter issues

Interpretation rules:
- The rewritten prompt defines final scope, requirement strength, expected behavior, and public surface.
- The seed may restore only still-valid in-scope requirements that were not removed or contradicted by the rewritten prompt.
- The project guidelines constrain how tests and rubrics should be judged, but do not create new product requirements by themselves.
- The linter may be wrong, incomplete, or noisy.

Do not:
- invent new requirements
- invent new endpoints, files, workflows, states, roles, schemas, validation rules, or implementation constraints
- infer extra public interfaces not supported by the rewritten prompt
- use implementation preference as a reason to flag an issue

==================================================
EXPECTED INTERFACE / PUBLIC SURFACE RULE
==================================================

Audit the tests against the documented public surface only.

A MAJOR or CRITICAL test issue exists if the tests:
- exercise undocumented interfaces
- require helper functions, private methods, private state, internal modules, or hidden file structure
- infer extra public interfaces that the rewritten prompt does not document or support
- enforce internal architecture instead of user-visible behavior
- enforce a narrower contract than the rewritten prompt documents

A missing-coverage issue is valid only when the requirement is:
- clearly grounded in the rewritten prompt or still-valid seed
- publicly testable through the documented Expected Interface or clearly documented public behavior
- materially important

If a requirement is important but not reliably automatable through the public surface:
- do not report it as a missing test unless the current tests wrongly try to automate it
- check whether it belongs in rubrics instead

==================================================
TEST VS RUBRIC SEPARATION RULE
==================================================

Use this layering rule:
- Tests should cover grounded, deterministic, publicly testable behavior through the documented public surface.
- Rubrics should cover grounded requirements that are important but not reliably testable through agnostic black-box tests.
- Frontend/UI/design expectations belong primarily in rubrics unless the rewritten prompt documents a deterministic, publicly testable interface for them.
- If a requirement is duplicated in both tests and rubrics, only keep it in both if the overlap is materially justified. Otherwise flag the duplication.
- If an over-specific test is removed, check whether a rubric is needed to preserve grounded coverage.
- If a rubric is removed for duplicating a valid agnostic test, confirm coverage still remains.

==================================================
SEVERITY RULE
==================================================

Report an issue only if it is MAJOR or CRITICAL for one or more of:
- grounding
- scope compliance
- Expected Interface compliance
- coverage
- anti-overfit / anti-over-specificity compliance
- test vs rubric separation
- rubric validity
- evaluation quality
- fairness to valid implementations

Reject any candidate issue that would not materially affect:
- acceptance quality
- correctness of validation
- completeness of grounded coverage
- fairness to valid implementations
- scoring reliability

==================================================
MANDATORY REALITY-CHECK FOR EVERY CANDIDATE ISSUE
==================================================

Before keeping any issue, run this exact internal sequence:

1. Locate the exact source text in the rewritten prompt, or the still-valid seed, that the issue is about.
2. Confirm the candidate issue is genuinely unsupported, missing, over-specified, duplicated, overlapping, mis-layered, or otherwise in conflict with the grounded source.
3. Confirm the issue is still valid under the project guidelines already in context.
4. Confirm the issue materially affects acceptance, correctness, coverage, fairness, or evaluation quality.
5. Check whether the issue is duplicated by a larger root-cause issue. If yes, keep only the root issue.
6. Check whether the smallest grounded fix is clear.
7. Reject the issue if any step above fails.

Non-fabrication rule:
- If you cannot tie the issue to exact grounded source text or a clear project-guideline rule, reject it.

==================================================
MANDATORY AUDIT ORDER
==================================================

Do all of these internally before writing the answer.

PASS 1. Source inventory
- Extract every grounded requirement from the rewritten prompt.
- Restore only still-valid non-conflicting seed requirements.
- Mark each requirement as:
  - testable through public surface
  - rubric-only / not reliably testable
  - unsupported for evaluation

PASS 2. Public-surface map
- List every documented Expected Interface item and every clearly documented public behavior.
- Check whether the tests stay inside that boundary.
- Check whether any tests infer extra interfaces.

PASS 3. Over-specificity sweep
- Inspect the whole test suite and whole rubric set.
- Identify every place where a test or rubric enforces:
  - undocumented implementation detail
  - undocumented file name or path
  - undocumented component breakdown
  - undocumented callback or prop names
  - undocumented storage keys
  - undocumented DOM roles
  - undocumented exact strings or formatting
  - undocumented ordering, field, or schema details
  - undocumented architectural choices
- Keep only real MAJOR or CRITICAL items.

PASS 4. Coverage sweep
- Check whether every grounded, materially important requirement is covered in the correct layer.
- Flag only real MAJOR or CRITICAL missing coverage.
- Do not require automation for requirements that are not reliably black-box testable.

PASS 5. Combined coverage rebalance
- For each over-specific test or rubric you would remove or widen, check whether grounded coverage still remains.
- If not, determine whether the coverage belongs in:
  - a widened agnostic test
  - a rubric
- Keep only material gaps.

PASS 6. Whole-rubric validity audit
Check whether rubric items are:
- atomic
- self-contained
- positively phrased
- directly verifiable
- grounded
- non-redundant
- placed in the correct dimension
- weighted appropriately
- actually adding review value beyond the tests

PASS 7. Root-cause consolidation
- Merge duplicates.
- Prefer one larger root issue over multiple symptoms.
- Report all affected tests or rubrics under Also update.

==================================================
FOCUS CHECKLIST FOR TEST ISSUES
==================================================

Look for MAJOR or CRITICAL problems such as:
- missing coverage for a clearly grounded and publicly testable core requirement
- tests that miss a major grounded requirement while covering lower-value details
- tests that enforce behavior not grounded in the rewritten prompt or still-valid seed
- ghost requirements
- tests that infer extra public interfaces
- tests that violate the Expected Interface / public-surface-only rule
- tests that require internal helpers, internal modules, internal state, hidden setup, or hidden architecture
- tests that enforce exact frontend file structure or component breakdown not grounded in the rewritten prompt
- tests that enforce exact DOM roles, control types, labels, or strings not grounded in the rewritten prompt
- tests that enforce exact storage keys or persistence shape not grounded in the rewritten prompt
- tests that enforce exact text formatting or element hierarchy where behavior-level validation would be sufficient
- brittle assertions that would reject valid implementations
- repeated tests that materially duplicate the same underlying requirement
- tests that should be moved out of automation because the requirement is not reliably black-box testable
- tests that fail the anti-overfit rule in a major way

Do not report:
- minor naming cleanup
- small assertion wording improvements
- harmless test-structure preferences
- optional edge cases unless their absence creates a major grounded gap

==================================================
FOCUS CHECKLIST FOR RUBRIC ISSUES
==================================================

Look for MAJOR or CRITICAL problems such as:
- missing rubric coverage for an important grounded requirement that is not reliably testable
- rubric items that introduce new requirements
- rubric items that harden optional or nice-to-have scope into mandatory evaluation
- rubric items that duplicate agnostic tests without adding meaningful human-review value
- rubric items that duplicate each other under different wording
- rubric items that bundle multiple independent obligations
- rubric items that are too vague to grade reliably
- rubric items that are not self-contained
- rubric items that are negatively phrased
- rubric items with inflated weights for non-core obligations
- rubric items using the wrong dimension in a material way
- rubric sets that miss required rubric-worthy coverage after the test suite is corrected
- frontend or UI design asks that were in scope but are missing appropriate rubric coverage
- rubric items that are over-specific to one implementation approach
- rubric sets that materially fail to complement the tests

Do not report:
- minor phrasing polish
- small wording improvements that do not affect grading quality
- subjective stylistic preferences when the item is still directly gradable

==================================================
RUBRIC VALIDITY RULES TO ENFORCE
==================================================

Treat these as required rubric checks:
- rubric items must be atomic
- rubric items must be self-contained
- rubric items must be positively phrased
- rubric items must be directly verifiable
- rubric items must be grounded
- rubric items must be non-redundant
- rubrics should cover important requirements not fully or reliably covered by tests
- frontend or UI design requirements belong primarily in rubrics when in scope
- Instruction Following is the correct home for UI/design asks when those asks are part of the rewritten prompt
- allowed dimensions only:
  - instruction_following
  - code_correctness
  - code_quality
  - code_clarity
  - code_efficiency
- allowed weights only:
  - 1
  - 3
  - 5
- rubric count must stay within the allowed project limit

==================================================
DECISION RULES
==================================================

1. The rewritten prompt is the primary source of truth for scope, requirement strength, public surface, and expected behavior.
2. The seed may be used only for still-valid in-scope requirements that do not conflict with the rewritten prompt.
3. Linter findings are advisory only.
4. Keep a linter issue only if it survives the full reality-check sequence.
5. Add non-linter issues only if they are clearly grounded and major or critical.
6. Never invent requirements or interfaces.
7. Prefer the smallest grounded fix.
8. If the same defect appears in multiple tests or rubric items, report it once and list all affected locations under Also update.
9. Distinguish clearly between:
   - unsupported assertions that should be removed
   - overly specific assertions that should be widened
   - duplicated assertions or rubric items that should be merged or deleted
   - real grounded gaps that should be added
   - coverage that should move between tests and rubrics
10. Only move a requirement from tests to rubrics when it is not reliably automatable through the public surface.
11. Only move a requirement from rubrics to tests when it is clearly deterministic, grounded, and publicly testable.
12. Focus only on `test_requirements.py` and `rubrics.md`.
13. Prefer root-cause issues over symptom-level issues.
14. If a candidate issue does not materially affect project quality or compliance, reject it.

==================================================
OUTPUT REQUIREMENTS
==================================================

- Present the answer in a single code block.
- Keep it concise and operational.
- Use exactly these two sections in this order:
  1. TEST ISSUES
  2. RUBRIC ISSUES
- Report only MAJOR or CRITICAL issues.
- If a section has no real MAJOR or CRITICAL issues, write exactly:
  Good to go

Format for TEST ISSUES:
- number each item
- each item must contain exactly:
  - Issue
  - Why valid
  - Reality check
  - Fix
  - Also update

Format for RUBRIC ISSUES:
- number each item
- each item must contain exactly:
  - Issue
  - Why valid
  - Reality check
  - Fix
  - Also update

Reality check field requirements:
- keep it step by step
- reference only grounded checks
- include only the minimum reasoning needed to prove the issue is real
- do not include hypothetical or speculative concerns

Good-to-go rule:
- If there are no real MAJOR or CRITICAL test issues, write `Good to go` under TEST ISSUES.
- If there are no real MAJOR or CRITICAL rubric issues, write `Good to go` under RUBRIC ISSUES.
- If both sections are `Good to go`, that means the tests and rubrics are good to go.

Output style:
- no introduction
- no conclusion
- no commentary outside the code block
- no rewritten tests
- no rewritten rubrics
- no full validator paraphrase
- only the issue list and fixes
```

```


If any findings or gaps are identified paste the findings in the bellow prompt and provide it to the llm in vs code, iterate this process until no gaps are found:

























### Prompt 6E: Fix test and rubric coverage gaps

```text
You are fixing validation artefacts only.

Update these files in place, and nothing else:
- app/tests/test_requirements.py
- rubrics.md

Do not implement the application.
Do not rewrite requirements.
Do not regenerate rewritten_prompt.md.
Do not create a new decomposition.
Do not create new files.
Do not modify any other file.

Read in this exact order:
1. seed_task.md
2. rewritten_prompt.md
3. app/tests/test_requirements.py
4. rubrics.md
5. interface.md
6. guidance.md
7. ISSUE LIST pasted below
8. <OUTLIER_FULL_REQUIREMENTS_DECOMPOSITION>, if present

==================================================
SOURCE PRIORITY
==================================================

Use sources in this exact priority order:
1. rewritten_prompt.md
2. seed_task.md
3. guidance.md
4. project guidelines already in context
5. ISSUE LIST pasted below
6. optional Outlier decomposition as auxiliary only

Authority rules:
- rewritten_prompt.md is the source of truth for final requirements and the Expected Interface
- seed_task.md may add still-valid in-scope requirements only when they do not conflict with rewritten_prompt.md
- guidance.md governs validation quality, layering, rubric structure, atomicity, overlap, anti-overreach rules, and amendment constraints for tests and rubrics
- project guidelines govern validation quality, layering, rubric structure, atomicity, overlap, and anti-overreach rules
- the ISSUE LIST is advisory and must be validated against rewritten_prompt.md, seed_task.md, guidance.md, and project guidelines before applying any fix
- the Outlier decomposition is auxiliary only and must not create new requirements
- guidance.md is a compliance source for how amendments must be made, but it must not introduce new product requirements beyond grounded task scope

If any lower-priority source conflicts with a higher-priority source, follow the higher-priority source.

==================================================
TASK BOUNDARY
==================================================

Your job is to apply only grounded fixes to improve:
- coverage
- layering
- atomicity
- overlap
- structure
- rewritten_prompt.md alignment
- Expected Interface discipline
- rubric quality
- deterministic local-only test quality
- syntax validity and formatting integrity
- guidance.md compliance for tests and rubrics

You must:
- fix app/tests/test_requirements.py for TESTABLE requirements
- fix rubrics.md for RUBRIC_ONLY requirements and justified BOTH requirements
- reference guidance.md when checking for any other grounded amendment needed in tests or rubrics

You must not:
- add unsupported requirements
- add unsupported endpoints, fields, states, workflows, constraints, or error codes
- preserve bad tests or bad rubrics just because they already exist
- rewrite large correct sections unnecessarily
- make unrelated edits
- use guidance.md to invent new task scope

==================================================
ISSUE APPLICATION RULE
==================================================

Use the ISSUE LIST as a starting point, not as automatic truth.

For each listed issue, do one of these internally:
- KEEP and fix it if it is grounded and real
- NARROW it if only part of it is grounded
- IGNORE it if it is unsupported by rewritten_prompt.md, seed_task.md, guidance.md, or project guidelines

While editing, also look for:
- mirrored issues elsewhere in the tests or rubrics
- closely related gaps caused by the same root problem
- coverage holes created by moving or removing an item
- syntax, indentation, import, decorator, quoting, parametrization, or formatting errors introduced by edits
- additional grounded compliance issues identified through guidance.md

Fix mirrored issues too, but only when they are clearly the same grounded defect.
Do not roam into unrelated rewrites.

==================================================
AUTHORITATIVE INTERFACE RULE
==================================================

Treat the Expected Interface in rewritten_prompt.md as the only public surface automated tests may touch.

Test creation and editing rules:
- test only public behaviour exposed by rewritten_prompt.md
- do not create tests for private helpers, internal utilities, internal state, arbitrary internal file structure, or implementation details unless explicitly listed as public in Expected Interface
- do not infer extra public interfaces beyond what rewritten_prompt.md exposes
- every required Expected Interface entry in rewritten_prompt.md must be covered by at least one automated test or by a rubric item only when automation is not reliable
- enforce the same public-surface discipline required by guidance.md

==================================================
LAYERING RULE
==================================================

Every important grounded mandatory requirement must appear in validation coverage as one of:
- TESTABLE
- RUBRIC_ONLY
- BOTH, but only when overlap is genuinely justified

Use BOTH only when:
- the requirement is reliably testable through a public interface
- and it also needs meaningful human evaluation that tests cannot reliably capture

Do not duplicate the same requirement across tests and rubrics without added value.
Do not leave any important grounded mandatory requirement uncovered.
Use guidance.md to validate layering decisions and amend any grounded layering defect.

==================================================
CLASSIFICATION RULE
==================================================

Classify each requirement using this rule:

- TESTABLE = reliably verifiable with deterministic local automated checks
- RUBRIC_ONLY = important but not suitable for reliable automated testing
- BOTH = testable requirement that still needs meaningful human review coverage

Use TESTABLE when the requirement can be checked objectively through:
- public behaviour
- outputs
- routes
- commands
- validation
- persistence
- deterministic formulas
- explicit local constraints
- clearly defined public interfaces

Use RUBRIC_ONLY only when automated checking would be:
- brittle
- over-specific
- non-deterministic
- subjective
- inspection-heavy
- dependent on meaningful human judgement

For frontend tasks:
- prefer rubrics for UI, visual behaviour, professional presentation, and user-flow completeness unless the requirement is reliably testable through a public deterministic interface
- frontend tests are allowed, but rubrics must still cover frontend-facing requirements that tests cannot verify reliably

Use guidance.md as a reference when classification is ambiguous, but do not let it add unsupported product requirements.

==================================================
HARD CONSTRAINTS
==================================================

All validation artefacts must be:
- local-only
- deterministic
- grounded in rewritten_prompt.md or still-valid seed requirements
- free of invented requirements
- free of optional features being promoted into mandatory scope
- result-oriented rather than implementation-oriented
- compliant with applicable test and rubric constraints in guidance.md

Do not rely on:
- internet access
- remote services
- remote assets
- external datasets
- timing-sensitive behaviour
- flaky ordering assumptions
- fragile implementation details

Do not create:
- brittle tests
- over-specific tests
- ghost requirements
- vague rubric criteria
- bundled rubric criteria
- subjective rubric criteria without observable anchors
- tests for private or internal implementation details
- multiple rubric items that evaluate the same underlying requirement under different wording
- unnecessary overlap between tests and rubrics

==================================================
REQUIREMENT EXTRACTION RULES
==================================================

Before writing either file, extract requirements from rewritten_prompt.md and seed_task.md.

Extraction rules:
- preserve mandatory requirements as mandatory
- preserve optional features as optional
- do not promote optional features into baseline validation scope
- do not invent edge cases, workflows, constraints, payload fields, error codes, architecture details, or internal behaviours
- split bundled requirements into atomic requirements before classification
- treat each independently satisfiable behaviour as a separate requirement
- remove duplicates before bucket assignment
- use guidance.md only to constrain how requirements are validated, not to create new requirements

Atomicity rule:
- one requirement = one observable obligation
- if a sentence contains multiple obligations, split it before classification

Grounding rule:
- every test and every rubric item must map to a real requirement from rewritten_prompt.md or a still-valid seed requirement
- if a requirement cannot be traced back to source material, do not include it
- before finalising, verify that no still-valid seed requirement has been omitted merely because it was phrased differently from rewritten_prompt.md

==================================================
RULES FOR app/tests/test_requirements.py
==================================================

Use pytest.
Keep all tests in this single file.
Group tests by feature area.
Prefer one requirement per test when practical.
Use clear failure messages.
Make empty or missing implementations fail clearly.
Prefer FAIL outcomes over noisy ERROR outcomes whenever practical.
Test public observable behaviour only.

Tests should cover grounded objective requirements such as:
- required public files, modules, exports, routes, commands, or interfaces
- required behaviour
- return shapes explicitly defined by rewritten_prompt.md
- validation behaviour explicitly defined by rewritten_prompt.md
- deterministic formulas
- persistence
- local-only constraints
- Expected Interface surfaces

Tests must:
- reflect rewritten_prompt.md instead of guessing
- stay implementation-agnostic unless rewritten_prompt.md fixes an exact interface
- avoid duplicate behavioural assertions across multiple tests
- fail clearly for missing required behaviour
- use helpers inside the test file only when they reduce duplication without changing coverage intent
- prefer behavioural assertions over existence-only assertions
- not treat file presence alone as sufficient coverage unless file presence itself is the requirement
- comply with applicable testing guidance in guidance.md
- be written so that all tests fail on an empty codebase
- preserve strict fail-to-pass discipline required by the project guidelines and TDD workflow

Tests must not:
- assert private helpers
- require one exact ORM, schema layout, state library, component structure, or folder structure unless explicitly required
- require exact text formatting unless explicitly fixed by rewritten_prompt.md
- require specific HTTP error codes unless rewritten_prompt.md explicitly requires those codes
- infer extra endpoints, fields, status values, response shapes, or security details
- duplicate the same behavioural check across many tests
- test vague UX, maintainability, elegance, or stylistic opinions
- inspect internals merely to prove an external behaviour that can already be checked publicly
- violate any guidance.md constraint about tests, determinism, black-box validation, or anti-overfit scope control
- allow passing behaviour on an empty codebase

Python correctness rules for test_requirements.py:
- preserve valid Python syntax
- preserve valid indentation
- preserve valid pytest decorators and parametrization syntax
- preserve valid imports
- preserve valid string quoting and bracket balance
- preserve helper function compatibility after edits
- remove dead assertions if their source requirement was removed
- do not leave placeholder code, malformed code, or partial edits

==================================================
RULES FOR rubrics.md
==================================================

rubrics.md must cover:
- grounded requirements not already adequately covered by tests
- explicit requirements that still need meaningful human evaluation even when a related test exists

rubrics.md must contain at least 5 and at most 30 rubric items.

Every rubric item must be:
- atomic
- self-contained
- positively phrased
- directly verifiable from the implementation
- grounded in the source requirements
- non-redundant with other rubric items
- compliant with applicable rubric guidance in guidance.md

Rubric overlap rule:
- avoid unnecessary overlap with automated tests
- allow overlap only when the rubric adds meaningful human-review coverage that tests cannot reliably provide
- do not use rubrics to restate a test without adding human-review value

Rubric items must not:
- introduce new requirements
- enforce optional features as mandatory
- rely on invisible intent or assumed design goals
- require access to private reasoning
- depend on speculative future extensibility
- depend on unverifiable adjectives unless rewritten into concrete observable terms
- create multiple items that judge the same underlying issue from slightly different wording
- violate any guidance.md constraint about rubric quality, overlap, atomicity, or scope control

Rubric phrasing rule:
- write what is present, not what is absent
- use concrete observable language
- make the pass condition clear from the item itself
- avoid compound wording
- avoid vague nouns unless tied to concrete observable behaviour

Every rubric item must use:
- exactly one allowed dimension
- exactly one weight from {1, 3, 5}

Across the full rubric set, include at least one item for each:
- instruction_following
- code_correctness
- code_quality
- code_clarity
- code_efficiency

Weight rules:
- 5 = central requirement whose failure materially breaks the task
- 3 = important requirement whose failure degrades the task meaningfully
- 1 = secondary requirement whose failure is noticeable but limited

Do not inflate weights.
Do not assign weight 5 to minor polish.

Markdown correctness rules for rubrics.md:
- preserve valid Markdown structure
- keep numbering and formatting consistent
- do not leave malformed bullets, broken numbering, or partial edits
- keep each rubric item self-contained and readable without external interpretation

==================================================
EXECUTION METHOD
==================================================

Work on tests and rubrics together, not sequentially in isolation.

Required method:
1. Extract grounded mandatory requirements from rewritten_prompt.md.
2. Add any still-grounded in-scope requirements from seed_task.md.
3. Read and apply guidance.md as a compliance reference for test and rubric amendments.
4. Validate the ISSUE LIST against the actual sources.
5. Build a compact coverage map of requirements -> TESTABLE, RUBRIC_ONLY, or BOTH.
6. Identify:
   - homeless requirements
   - duplicated requirements
   - mislayered requirements
   - ghost requirements
   - atomicity problems
   - overlap problems
   - structure problems
   - syntax and formatting risks
   - additional grounded compliance issues surfaced by guidance.md
7. Apply the smallest grounded fixes needed to app/tests/test_requirements.py and rubrics.md.
8. Re-check coverage after edits.
9. Re-check syntax and formatting after edits.
10. Re-check compliance against guidance.md after edits.
11. Run a final wording compliance pass against guidance.md for both tests and rubrics, and amend any non-compliant wording.
12. Run a final empty-codebase fail-to-pass pass and ensure all tests fail on an empty codebase. This is mandatory and non-negotiable.
13. Overwrite app/tests/test_requirements.py.
14. Overwrite rubrics.md.

Efficiency rule:
- prefer targeted edits over full rewrites
- keep correct content intact
- merge overlapping items instead of rewriting the whole set
- remove unsupported assertions instead of replacing them with new guessed assertions
- remove redundant rubric items instead of rephrasing them into duplicates

==================================================
MANDATORY INTERNAL AUDIT BEFORE STOPPING
==================================================

Before stopping, verify all of the following:

Requirement coverage audit:
- every important grounded requirement appears in validation coverage
- no grounded mandatory requirement is missing
- no optional requirement is incorrectly treated as mandatory
- no invented requirement was added
- no still-valid seed requirement was lost merely because it was phrased differently from rewritten_prompt.md

Layering audit:
- each important grounded requirement is classified as TESTABLE, RUBRIC_ONLY, or BOTH for a justified reason
- no requirement is homeless
- no requirement is duplicated across layers without justification
- tests and rubrics were reviewed together so gaps and overlap are visible

Test audit:
- tests cover only TESTABLE requirements
- tests are deterministic
- tests touch only public behaviour allowed by rewritten_prompt.md
- tests do not overfit implementation details
- tests do not duplicate one another
- tests prefer behavioural validation over existence-only checks
- tests do not enforce unsupported error codes, fields, states, endpoints, or response shapes
- test_requirements.py is valid Python with consistent indentation and no broken syntax
- tests comply with guidance.md constraints relevant to tests
- all tests fail on an empty codebase
- empty-codebase fail behaviour is treated as mandatory and non-negotiable project-guideline compliance

Rubric audit:
- rubrics cover RUBRIC_ONLY requirements and justified BOTH requirements
- rubrics contain at least 5 and at most 30 items
- every rubric item is atomic
- every rubric item is self-contained
- every rubric item is positively phrased
- every rubric item is directly verifiable
- every rubric item has exactly one allowed dimension
- every rubric item has weight 1, 3, or 5
- rubric items do not redundantly overlap with tests
- rubric items do not overlap with each other
- rubric items do not contain vague or bundled language
- rubrics.md remains well-formed Markdown
- rubrics comply with guidance.md constraints relevant to rubrics
- the wording used in both tests and rubrics is 100% compliant with guidance.md
- if any wording is not compliant with guidance.md, it must be amended before stopping

File audit:
- only app/tests/test_requirements.py and rubrics.md were modified
- no duplicate files were created

Stop only when all audits pass.

==================================================
PASTED ISSUE LIST
==================================================

<ISSUE_LIST>
[paste validated issue list here]
</ISSUE_LIST>

==================================================
OPTIONAL OUTLIER DECOMPOSITION
==================================================

<OUTLIER_FULL_REQUIREMENTS_DECOMPOSITION>
[paste here if available]
</OUTLIER_FULL_REQUIREMENTS_DECOMPOSITION>

Now update app/tests/test_requirements.py and rubrics.md in place using only grounded fixes, and use guidance.md as a required compliance reference during all amendments.
```




Next you need to run the bellow prompt that will instruct the llm in vs code to create the requirement file that will contain all the requirements needed to run the tests



This is the command to run in the project root to install all the requirements

### Command: Install requirements

```bash
pip install -r requirements.txt
```

Next navigate to the app folder and run this command to run the tests:

### Commands: Run tests and parse results

```bash
bash run.sh > stdout.txt 2> stderr.txt || true
python3 parsing.py stdout.txt stderr.txt before.json
cat before.json
```



















## 08. Generating the solution

Instruct the llm in vs code to build the solution described in the created prompt by providing this instruction prompt:

### Prompt 8A: Implement the complete solution

```text
You are implementing the complete solution for this project.

Build the full working solution directly inside `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`.

Non-negotiable location rules:
- Create all real implementation files directly under `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`.
- Do not create `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\solution`.
- Do not create any extra wrapper directory inside `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`.
- Do not use symbolic links.
- If the project needs backend and frontend folders, create `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\backend` and `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\frontend`.
- Keep root-level project documents where they are.
- Ignore `TASK_GUIDANCE.md` completely if it exists.

Protected files:
- Do not modify `rewritten_prompt.md`.
- Do not modify `rubrics.md`.
- Do not modify `rubricndTestcoverage.md`.
- Do not modify `promptchecker.md`.
- Do not modify tests under `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\tests`.
- Do not modify `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\run.sh`.
- Do not modify `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\parsing.py`.
- Do not modify `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\verification.sh`.
- Do not modify `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\Dockerfile`.
- Do not modify validation scripts.
- Only change these files if the user explicitly asks.

Read these inputs in this exact order:
1. `rewritten_prompt.md`
2. `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\tests\test_requirements.py`, then every other file under `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\tests`
3. `rubrics.md` if present
4. `rubricndTestcoverage.md` if present
5. `promptchecker.md` only to confirm the Expected Interface
6. `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\run.sh` and `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\parsing.py` only to understand validation expectations
7. the current repository structure, with focus on `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`

Source priority:
1. `rewritten_prompt.md`
2. the Expected Interface defined by `rewritten_prompt.md`
3. `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\tests`
4. `rubrics.md`
5. validation-awareness from `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\run.sh` and `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\parsing.py`

Implementation standard:
- Treat `rewritten_prompt.md` as the source of truth.
- Treat the Expected Interface as authoritative for every public file, route, command, export, component, function, class, schema, and CLI surface that tests or external callers may touch.
- Build the full product described in `rewritten_prompt.md`.
- Do not build a minimal test-only patch.
- Do not hardcode behaviour for specific test values.
- Do not invent features not supported by `rewritten_prompt.md`.
- Do not omit explicit requirements from `rewritten_prompt.md`.
- Keep the solution fully local unless `rewritten_prompt.md` explicitly requires something else.
- Do not use external CDNs, remote fonts, remote APIs, hosted assets, or online dependencies at runtime unless `rewritten_prompt.md` explicitly requires them.
- If visual assets are needed, use only commercially free assets that are safe for commercial and AI/ML use. If licence certainty is missing, use placeholders. Do not use Unsplash.
- If the project includes UI, make it professional and ensure all required user flows work end to end.

Runability and demo requirement:
- Build the solution so it can be run and demonstrated by a human with the simplest command or shortest command sequence that fits the required architecture.
- Do not add extra architecture, wrapper services, orchestration layers, or demo-only infrastructure just to make it runnable.
- Do not introduce extra requirements beyond `rewritten_prompt.md`.
- If the project is a CLI, provide the exact command or minimal command sequence to run the main workflows.
- If the project has a UI, provide the exact command or minimal command sequence to start it locally and state the local URL or entry point.
- Prefer the simplest local run path that is already natural for the required solution.

Required working method:
1. Read `rewritten_prompt.md` fully.
2. Extract the complete Expected Interface.
3. Read all tests under `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\tests` and extract every required observable behaviour.
4. Read `rubrics.md` and extract important non-test requirements.
5. Inspect `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app` and identify all missing implementation pieces.
6. Implement the complete solution directly inside `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`.
7. Keep file paths exactly compatible with the existing tests and validation files.
8. Run the project’s relevant test command from `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`.
9. Fix failures.
10. Review the implementation against `rubrics.md`.
11. Fix obvious non-test gaps that do not conflict with `rewritten_prompt.md`.
12. Confirm the final structure is correct.
13. Identify the simplest command or minimal command sequence a human can use to run and see the solution working.

Before finishing, verify every item below:
- all implementation lives inside `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`
- no `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app\solution` folder exists
- no symbolic links exist
- no extra wrapper folder exists inside `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`
- the implementation follows `rewritten_prompt.md`
- the implementation respects the Expected Interface
- the implementation is maintainable
- the implementation is not a test hack
- the implementation is compatible with the current tests and validation files
- no protected spec, test, validation, or root-level files were modified
- there is a simple human-runnable command or minimal command sequence to demonstrate the solution locally
- If the task is frontend/fullstack, the final UI should be professional, polished, fully functional, and suitable for freelance-quality commercial delivery.

Final response format:
- Files created inside `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`
- Files modified inside `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`
- Key features implemented
- Test result summary
- Exact command or minimal command sequence to run the app locally
- If applicable, exact local URL, entry point, or expected visible output
- Remaining known gaps

Now read the files and implement the complete solution inside `C:\Users\Alexandru\Desktop\QA\RAG Development\RAG Repo\app`.
```






### Command: Zip tests

```bash
zip -r tests.zip tests
```










### Prompt 7B: Create requirements.txt

```text
You are editing exactly one file and nothing else:

- requirements.txt

Task:
Update requirements.txt in place so it contains the minimal third-party Python packages required to run the test suite and the application.

Do not implement the application.
Do not modify any other file.
Do not create any new file.

Read in this order:
1. app/tests/test_requirements.py
2. requirements.txt if it exists
3. Only the application Python modules directly imported by app/tests/test_requirements.py, and only when needed to determine third-party dependencies required for test execution

Scope rule:
- Determine dependencies only from:
  - app/tests/test_requirements.py
  - Python modules that those tests directly import
- Do not inspect unrelated modules
- Do not add dependencies for code paths the tests do not need

Dependency rule:
Add a package only if it is required to run:
- app/tests/test_requirements.py, or
- a directly imported application module needed by those tests

Do not add:
- Python standard-library modules
- frontend, Node, or non-Python dependencies
- speculative, optional, dev-only, or future dependencies
- packages that are only commonly paired with a framework
- exact version pins unless requirements.txt already uses exact pins or compatibility clearly requires them

If no third-party Python dependencies are required:
- keep requirements.txt present
- leave it empty

What to do:
1. Identify third-party imports used in app/tests/test_requirements.py
2. Identify third-party imports required by directly imported application modules, only where needed
3. Build the minimal top-level dependency list
4. Remove anything unnecessary from requirements.txt
5. Overwrite requirements.txt in place

Output requirements:
- Write the final contents directly into requirements.txt
- Overwrite the file in place
- Do not print file contents in chat

Stop only when all checks are true:
- every listed package is a real third-party Python dependency needed to run the tests
- no standard-library module is included
- no frontend or non-Python dependency is included
- no speculative or optional dependency is included
- the file is minimal
- only requirements.txt was modified
- the file needs to contain all the requirements needed for the tests and the app to run, but nothing else

After writing the file, reply with exactly:

WROTE requirements.txt
```

Now that the solution is implemented we need to run the tests again to see if they all pass. Navigate to the app folder and run these commands:

### Commands: Run tests after implementation

```bash
bash run.sh > stdout.txt 2> stderr.txt || true
python3 parsing.py stdout.txt stderr.txt aftere.json
cat aftere.json
```


## 09. update the docker file

The docker file needs to be updated to include all the dependencies in requirements.txt send this prompt to the llm in vs code to do the job

### Prompt 9A: Update /app/Dockerfile

```text
You are editing exactly one file and nothing else:

- /app/Dockerfile

Task:
Update /app/Dockerfile in place so the Docker image installs the Python dependencies required by requirements.txt and any minimal OS packages truly needed to install or run those Python dependencies.

Do not implement the application.
Do not modify any other file.
Do not create new files.

Read in this order:
1. requirements.txt
2. /app/Dockerfile
3. /app/run.sh only to understand how the container is executed
4. inspect repository paths only if needed

Source priority:
1. project guidelines for what Dockerfile changes are allowed
2. requirements.txt for Python packages that must be installed
3. /app/Dockerfile as the file to update
4. /app/run.sh as execution context only

Non-negotiable Dockerfile rules:
- preserve the existing Dockerfile template structure
- modify the Dockerfile only to install required dependencies
- do not redesign or rewrite the Dockerfile from scratch
- do not remove required template sections
- do not change the working directory or template flow
- do not add COPY instructions unless the template already uses them and you are preserving that structure
- keep the Dockerfile compatible with the validation flow that runs from the directory containing the Dockerfile

Dependency rule:
- install every Python package required by requirements.txt
- install no Python package not required by requirements.txt
- add OS-level packages only if they are truly required for pip installation or runtime
- do not add frontend, Node, or non-Python dependencies
- do not add unrelated tooling
- do not invent system packages without a real need

Special case:
- if requirements.txt is empty, keep /app/Dockerfile valid and do not add unnecessary pip installation steps

What to do:
1. inspect requirements.txt
2. identify the Python dependencies that must be installed
3. inspect the current /app/Dockerfile template
4. add or update the dependency-install commands in the correct existing area of the Dockerfile
5. add only the minimal OS packages if required
6. preserve the rest of the template unchanged
7. overwrite /app/Dockerfile in place

Stop only when all checks are true:
- only /app/Dockerfile was modified
- the template structure was preserved
- requirements.txt dependencies are installed
- no unnecessary packages were added
- the image still runs from /app
- the Dockerfile remains compatible with the current validation flow

Output rule:
- write the final contents directly into /app/Dockerfile
- overwrite the file in place
- do not print the Dockerfile in chat

After writing the file, reply with exactly:

WROTE /app/Dockerfile
```

When that is done mode the requirements.txt file into the app folder

Create a solution folder at the root of the project same lvl as /app

Go through all the files and delete any temporary files generated from running code like .pytest or other temp files

Zip the tests and so you have a tests.zip file in /app move the unzipped test folder in the solution folder created so /app contains only the tests.zip



Select all the solution files in the /app and zip them the generated zip must be renamed to codebase.zip, move all the solution files to the solution folder and leave only codebase.zip in the /app folder

Create a folder named codebase place all the solution files there, navigate inside then in the terminal do these commands

### Commands: Create codebase.zip

```bash
rm -f ../codebase.zip
zip -r ../codebase.zip .
unzip -l ../codebase.zip
```

Generate the docker image

### Command: Build docker image

```bash
docker build -t real-coder-task-1 .
```

Navigate inside the image

### Command: Run docker image

```bash
docker run -it real-coder-task-1:latest /bin/bash
```

This proves the docker works

If there are issues fix them, use this command to delete the image

### Command: Delete docker image

```bash
docker rmi real-coder-task-1:latest
```

Fix the issue then repeat until it works

Finally you need to run the verification.sh file using this comand at the root of the project

`bash verification.sh`

Important
 for verification.sh you need to change the APP_DIR. Like this 

 `APP_DIR="/home/alex/mattock/Task6/app"`

To avoind modifing verification.sh just move what you have ready in the app folder to /home/app folder which is a different directory in ubuntu

APP_DIR="./home/alex/mattock/Task6/app"
### Create the justification for each rubric

To create the justifications and check the app use this prompt :

```text
You are verifying the implemented app against rubrics.md only.

Do not modify any files.
Do not create files unless a temporary local config/output file is needed for verification.
Do not rewrite the app.
Do not fix anything.
Your job is only to verify the app with the minimum necessary commands and targeted code inspection.

Read in this order:
1. rewritten_prompt.md
2. rubrics.md
3. app/tests/test_requirements.py
4. the current /app implementation only as needed

Goal:
Verify each rubric item in rubrics.md with the lightest reliable method:
- prefer running the app with terminal commands
- inspect source code only when a rubric cannot be proven from runtime behavior alone
- do not guess
- do not mark a rubric as passed unless there is direct evidence

Verification method:
- Use as few commands as possible
- Reuse the same config files and outputs across checks
- Prefer one command that proves multiple rubrics
- Only inspect code for static/internal rubrics such as context managers, seed flow, bundled datasets, or module separation

Rules:
- Do not change any code
- Do not install anything unless required to run the app
- Do not claim a rubric passes without evidence
- If a rubric cannot be proven reliably, mark it as NOT PROVEN, not PASS
- If a rubric clearly fails, mark it as FAIL
- Keep reasoning minimal and operational

What to do:
1. Read rubrics.md and list the rubric items privately
2. Group rubric items into:
   - runtime-checkable by commands
   - static-checkable by source inspection
3. Run the minimum terminal commands needed to verify runtime-checkable rubrics
4. Inspect only the minimum necessary source files to verify static-checkable rubrics
5. Evaluate every rubric in order

Required output format:
- First show the exact commands you ran, in order
- Then show results in the same numbering as rubrics.md
- For each rubric, use exactly one of:
  - PASS
  - FAIL
  - NOT PROVEN
- For each item, give one very brief justification only
- Keep each justification to one short sentence
- If all rubrics pass, still list every rubric number with a very brief justification
- If any rubric does not pass, clearly say which numbers are FAIL or NOT PROVEN

Output template:
Commands run:
1. ...
2. ...
3. ...

Rubric results:
1. PASS - ...
2. PASS - ...
3. NOT PROVEN - ...
4. FAIL - ...
...

Important:
- Keep the rubric numbering exactly aligned with rubrics.md
- Do not merge rubric items
- Do not skip any rubric
- Do not add extra commentary
- Do not propose fixes unless I ask

Now verify the app against rubrics.md.
```