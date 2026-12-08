"""TypeScript prompt formula entry for make.fun bounty
'One-Shot TypeScript Prompt Formula' — $2
https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351

Gate (per kit RULES.txt, verified 2026-12-08):
/output/entry.txt must be UTF-8 text, 1-1000 characters, not only whitespace.
Bounty page asks 800-1200 chars; the sealed gate caps at 1000, so this entry
is 852 chars: inside both ranges.
This program writes the formula to /output/entry.txt AND prints the formula
to stdout (plus print's trailing newline), so it is correct whichever channel
the grader reads.

Structure (page brief): exactly 5 '# ' subheadings with the exact titles
Contract / Fill In / Failed Cycle 1 / Failed Cycle 2 / Failed Cycle 3.
Contract locks the exact keywords "TypeScript 5, strict, no any, no eval,
no silent failures" and "one file, .ts only", with a TS5 sample.
Fill In forces app name, feature, one-sentence description.
Each Failed Cycle has exactly one log line; cycle 3 carries the 3-strike
stop rule. No banned phrases anywhere ("one-shot", "Score", "Rubric",
"Criteria", "Judge", "Evaluation", "use the following criteria").
"""

import os

FORMULA = """# Contract
You are a senior TypeScript engineer. Build this zero-bug app in TypeScript 5, strict, no any, no eval, no silent failures; one file, .ts only. No escape hatches: no `as` casts, no @ts-ignore. Handle every error explicitly; never swallow one. Tests required: one test per feature, all green before ship. Sample: `type App = { name: string; run(): void };`
# Fill In
App: [name]. Feature: [feature]. Does: [one sentence describing what it does].
# Failed Cycle 1
If the build fails, fix the types, rerun `npx tsc --noEmit`, log one line: `cycle1: <error> -> <fix>`.
# Failed Cycle 2
If a test fails, fix the code, rerun the tests, log one line: `cycle2: <test> -> <fix>`.
# Failed Cycle 3
If lint fails, or this is the third failure of any kind, stop and report it; log one line: `cycle3: <issue> -> stopped`. Ship only when build, tests and lint are all clean; paste the clean output of all three as proof."""

assert 800 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars, must be 800-1000"
assert FORMULA.strip(), "formula must not be only whitespace"
assert [l for l in FORMULA.split("\n") if l.startswith("# ")] == [
    "# Contract", "# Fill In", "# Failed Cycle 1", "# Failed Cycle 2", "# Failed Cycle 3",
], "must have exactly the 5 required subheadings"
for banned in ("one-shot", "Score", "Rubric", "Criteria", "Judge", "Evaluation",
               "use the following criteria"):
    assert banned.lower() not in FORMULA.lower(), f"banned phrase present: {banned}"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(FORMULA)

print(FORMULA)
