---
name: gherkin-ac
description: Write and validate acceptance criteria as Gherkin (.feature files) for user stories. Use when drafting or reviewing acceptance criteria, converting AC to Given/When/Then, or checking that AC are testable, measurable and include a negative path.
---

# Gherkin acceptance criteria

## When to use
Any time a user story needs acceptance criteria, or existing criteria must be checked before Definition of Ready.

## How to write
1. One `.feature` file per story: `output/features/<EPIC-KEY>-<story-id>.feature`.
2. Header: `Feature: <story title>`, then the user story sentence as free text, then `# Sources:` and `# Open questions:` comment lines.
3. Optional `Background:` for shared Given steps.
4. 3-7 `Scenario:` blocks. Each scenario: at least one `Given`, exactly one `When`, at least one `Then`; `And`/`But` continue the previous keyword.
5. At least one scenario tagged `@negative` (error, invalid input, unavailable dependency, threshold not met).
6. Tag NFR and compliance IDs from the KB: `@NFR-P2`, `@C4`. Tag unknowns `@TBC`.
7. `Then` steps must be observable and measurable: a number with a unit, a state, a log entry, a visible message.
   Banned without a number: fast, quickly, minimum delay, user-friendly, appropriate, easy, robust, immediately, etc.
   If the number is unknown: use the KB default and write `(proposed)`, or write `TBC` and tag `@TBC`.
8. Use glossary terms from `kb/03-glossary.md`. No personal data in examples: use `<HCP question>` placeholders.
9. Use `Scenario Outline:` + `Examples:` when the same rule applies to several inputs.

## How to validate
Run the linter on every file you wrote and fix all errors before finishing:

```
python .claude/skills/gherkin-ac/scripts/lint_gherkin.py output/features
```
(On Windows use `py` if `python` is not found.) Report the linter summary in the DoR check: DoR2 passes only if the file has 0 errors.

## Example
See `reference/example.feature`.
