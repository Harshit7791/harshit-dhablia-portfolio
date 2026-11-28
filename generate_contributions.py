#!/usr/bin/env python3
"""
Generate complete redesigned S&AI Contributions pages:
1. contributions/index.html
2. contributions.html (root mirror)
3. contributions/R05-T051.html through R05-T060.html (standalone case study pages)
"""
import os

TASKS_DATA = [
  {
    "id": "R05-T051",
    "exercise": "knapsack",
    "title": "Resolve unexplained exclusion of 'no items' in knapsack",
    "category": "bug-fix tests documentation",
    "type_label": "Bug Fix &bull; Tests",
    "pr": "https://github.com/S-AI-Projects/bash/pull/92",
    "pr_num": "92",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T051",
    "files": "2 files changed (+130 / -1)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/6",
    "issue_num": "6",
    "level1": {
      "problem": "The canonical 'no items' test case was marked include = false in tests.toml without explanation, leaving its intended coverage unclear.",
      "action": "I checked upstream problem-specifications history, verified example.sh handles empty inputs cleanly, and removed the redundant exclusion flag.",
      "outcome": "In my branch, knapsack.bats regenerated with zero diff and all 8 Bats tests pass. Submitted PR #92 for review."
    },
    "level2": {
      "problem_narrative": "The exercise configuration file <code>exercises/practice/knapsack/.meta/tests.toml</code> contained an unexplained <code>include = false</code> flag on the legacy <code>'no items'</code> test case. Without a comment or rationale, it was unclear whether the Bash reference solution failed on empty inputs or whether the test was intentionally skipped.",
      "why_matter": "An unexplained test exclusion makes intended test coverage ambiguous for reviewers and future maintainers, because it looks like an unsupported edge case even when the solution already handles it.",
      "stepper": [
        {"title": "Identify Exclusion", "desc": "Located the unexplained include = false flag on the 'no items' entry in tests.toml."},
        {"title": "Check Spec History", "desc": "Found upstream problem-specifications had two UUIDs for 'no items': a legacy {} entry and a newer [] entry."},
        {"title": "Test Empty Input", "desc": "Ran the reference script against empty item inputs and verified it returned 0 cleanly."},
        {"title": "Remove & Document", "desc": "Removed the redundant exclusion flag, regenerated tests, and recorded the rationale."}
      ],
      "changes": "I removed the redundant <code>include = false</code> flag on the legacy <code>'no items'</code> entry in <code>exercises/practice/knapsack/.meta/tests.toml</code>, and documented the canonical test history, empty-input behavior, and technical rationale in <code>work/R05-T051/findings.md</code>.",
      "outcome": "I implemented the change in my branch, verified that <code>knapsack.bats</code> regenerated with zero unexpected diff and all 8 Bats tests pass (including <code>ok 1 no items</code>), and submitted PR #92 for upstream review.",
      "verifications": [
        {"name": "Test Generation", "desc": "python3 bin/generate_tests --no-pull knapsack regenerated the suite cleanly.", "status": "Passed"},
        {"name": "Diff Verification", "desc": "git diff --exit-code knapsack.bats confirmed zero unexpected changes.", "status": "Passed"},
        {"name": "Automated Tests", "desc": "bin/validate_one_exercise exercises/practice/knapsack passed 8/8 Bats tests.", "status": "Passed"},
        {"name": "Linting", "desc": "bin/configlet lint passed with 0 errors.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "exercises/practice/knapsack/.meta/tests.toml  |   2 +-\nwork/R05-T051/findings.md                     | 128 +++++++++++++++++++++++++\n2 files changed, 130 insertions(+), 1 deletion(-)",
      "tech_rationale": "Because the canonical 'no items' test was already generated via the newer reimplementing UUID (3993a824-c20e-493d-b3c9-ee8a7753ee59), removing the redundant exclusion on legacy UUID a4d7d2f0-ad8a-460c-86f3-88ba709d41a7 keeps tests.toml aligned with upstream while producing a zero-byte diff on knapsack.bats.",
      "commands": "$ python3 bin/generate_tests --no-pull knapsack\n$ git diff --exit-code exercises/practice/knapsack/knapsack.bats\n$ bin/validate_one_exercise exercises/practice/knapsack\n# ok 1 no items\n# ok 2 one item, too heavy\n# ... 8 tests, 0 failures\n$ bin/configlet lint"
    }
  },
  {
    "id": "R05-T052",
    "exercise": "grep",
    "title": "Create .meta/template.j2 for grep",
    "category": "tests maintenance",
    "type_label": "Tests &bull; Maintenance",
    "pr": "https://github.com/S-AI-Projects/bash/pull/93",
    "pr_num": "93",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T052",
    "files": "3 files changed (+170 / -1)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/52",
    "issue_num": "52",
    "level1": {
      "problem": "The grep exercise lacked a Jinja2 test template (.meta/template.j2), preventing automated regeneration of grep.bats from canonical specifications.",
      "action": "I authored template.j2 with setup/teardown fixture hooks for the required text files and Jinja2 loop logic covering all 25 test cases.",
      "outcome": "In my branch, grep.bats regenerates cleanly and passes all 25 Bats tests. Submitted PR #93 for review."
    },
    "level2": {
      "problem_narrative": "Because <code>exercises/practice/grep/.meta/template.j2</code> did not exist, maintainers could not run <code>bin/generate_tests grep</code> to regenerate <code>grep.bats</code> from canonical problem-specifications. Any update required manual edits to the Bats file, including managing its multi-file text fixtures.",
      "why_matter": "Having a generator template lets maintainers regenerate test suites deterministically when canonical specifications change, instead of editing Bats test files and fixture setup code by hand.",
      "stepper": [
        {"title": "Analyze Fixtures", "desc": "Inspected grep.bats to identify the three text fixtures (iliad.txt, midsummer-night.txt, paradise-lost.txt)."},
        {"title": "Design Template", "desc": "Drafted template.j2 with Bats setup() and teardown() hooks to create and clean up fixture files."},
        {"title": "Map CLI Flags", "desc": "Mapped canonical JSON test properties to Bash flag arrays and multi-file arguments."},
        {"title": "Verify Parity", "desc": "Regenerated grep.bats, checked the diff, and ran the full 25-test Bats suite."}
      ],
      "changes": "I created <code>exercises/practice/grep/.meta/template.j2</code> with <code>setup()</code> and <code>teardown()</code> fixture lifecycle hooks and Jinja2 loops emitting all 25 Bats test cases, and documented the design in <code>work/R05-T052/findings.md</code>.",
      "outcome": "I implemented the template in my branch, verified that <code>bin/generate_tests --no-pull grep</code> reproduces all 25 tests and passes <code>bin/validate_one_exercise</code>, and submitted PR #93 for review.",
      "verifications": [
        {"name": "Test Generation", "desc": "bin/generate_tests --no-pull grep parsed template.j2 and emitted all 25 cases.", "status": "Passed"},
        {"name": "Automated Tests", "desc": "bin/validate_one_exercise exercises/practice/grep passed 25/25 Bats tests.", "status": "Passed"},
        {"name": "Linting", "desc": "bin/configlet lint verified directory layout and template placement.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "exercises/practice/grep/.meta/template.j2 |  63 +++++++++++++++++++++++\nwork/R05-T052/findings.md                 | 107 +++++++++++++++++++++++++++++++++\n3 files changed, 170 insertions(+), 1 deletion(-)",
      "tech_rationale": "Encapsulating fixture creation in Bats setup() and cleanup in teardown() keeps each test isolated and prevents temporary text files from leaking across test runs.",
      "commands": "$ bin/generate_tests --no-pull grep\n$ bin/validate_one_exercise exercises/practice/grep\n# 1..25\n# ok 1 One file, one match, no flags\n# ... 25 tests, 0 failures\n$ bin/configlet lint"
    }
  },
  {
    "id": "R05-T053",
    "exercise": "ocr-numbers",
    "title": "Add missing ocr-numbers test coverage via mutation testing",
    "category": "tests",
    "type_label": "Tests &bull; Quality",
    "pr": "https://github.com/S-AI-Projects/bash/pull/94",
    "pr_num": "94",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T053",
    "files": "11 files changed (+453 / -1)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/53",
    "issue_num": "53",
    "level1": {
      "problem": "The ocr-numbers suite only tested invalid row counts with a 3-line input, allowing a buggy modulo check (% 2 instead of % 4) to pass all tests.",
      "action": "I built 7 mutant solutions and an automated runner, then added a 2-line edge test to template.j2 and regenerated ocr_numbers.bats.",
      "outcome": "In my branch, all 7 mutants are caught (100% kill rate) while all 17 Bats tests pass on the reference solution. Submitted PR #94 for review."
    },
    "level2": {
      "problem_narrative": "In OCR Numbers, valid grids must have a row count divisible by 4. The existing test suite only checked invalid row counts using a 3-line input. Because 3 fails both <code>% 2 == 0</code> and <code>% 4 == 0</code>, a faulty implementation using <code>(( ${#lines[@]} % 2 != 0 ))</code> passed every existing test.",
      "why_matter": "Without testing a row count that is divisible by 2 but not by 4 (such as 2 lines), the test suite could not catch off-by-divisor modulo bugs in submitted solutions.",
      "stepper": [
        {"title": "Identify Coverage Gap", "desc": "Noticed that 3-line inputs could not distinguish a % 2 check from the required % 4 check."},
        {"title": "Create Mutants", "desc": "Built 7 deliberate mutant scripts modifying modulo and length validation logic."},
        {"title": "Automate Runner", "desc": "Wrote run_mutants.sh to run the Bats suite against each mutant and record kill rates."},
        {"title": "Add 2-Line Test", "desc": "Added a 2-line input test case in template.j2 and regenerated ocr_numbers.bats."}
      ],
      "changes": "I added a track-specific 2-line invalid-grid test case to <code>exercises/practice/ocr-numbers/.meta/template.j2</code>, regenerated <code>ocr_numbers.bats</code>, and added a reproducible mutation-testing harness (<code>work/R05-T053/run_mutants.sh</code> and 7 mutant scripts) with findings.",
      "outcome": "In my branch, the updated test suite catches all 7 faulty mutants (100% kill rate) while passing all 17 tests on the reference solution. PR #94 is open for upstream review.",
      "verifications": [
        {"name": "Mutation Testing", "desc": "work/R05-T053/run_mutants.sh killed all 7/7 mutants (100% kill rate).", "status": "Passed"},
        {"name": "Automated Tests", "desc": "bin/validate_one_exercise exercises/practice/ocr-numbers passed 17/17 Bats tests.", "status": "Passed"},
        {"name": "Test Generation", "desc": "bin/generate_tests --no-pull ocr-numbers regenerated ocr_numbers.bats cleanly.", "status": "Passed"},
        {"name": "Linting", "desc": "bin/configlet lint passed with 0 errors.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "exercises/practice/ocr-numbers/.meta/template.j2 |  12 ++\nexercises/practice/ocr-numbers/ocr_numbers.bats   |  11 ++\nwork/R05-T053/run_mutants.sh                     |  54 ++++++++\nwork/R05-T053/mutant1.sh ... mutant7.sh          | 260 +++++++++++++++++++++++++\nwork/R05-T053/findings.md                        | 116 ++++++++++++\n11 files changed, 453 insertions(+), 1 deletion(-)",
      "tech_rationale": "A 2-line input sits on the parity boundary: it is even (passes % 2 == 0) but not a multiple of 4 (fails % 4 == 0), directly killing the modulo-2 mutant.",
      "commands": "$ bash work/R05-T053/run_mutants.sh\n# Mutant 1 (modulo % 2): KILLED (test 14 failed as expected)\n# Mutant 2..7: KILLED\n# Kill Rate: 100% (7/7)\n$ bin/validate_one_exercise exercises/practice/ocr-numbers\n# 1..17 ok - all passed"
    }
  },
  {
    "id": "R05-T054",
    "exercise": "diamond",
    "title": "Bring diamond example.sh up to style guide and shellcheck",
    "category": "maintenance",
    "type_label": "Maintenance &bull; Quality",
    "pr": "https://github.com/S-AI-Projects/bash/pull/95",
    "pr_num": "95",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T054",
    "files": "2 files changed (+136 / -59)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/54",
    "issue_num": "54",
    "level1": {
      "problem": "The diamond reference solution used unscoped global variables, lacked a main \"$@\" wrapper, and triggered warnings under shellcheck -o all.",
      "action": "I refactored example.sh to follow the Google Shell Style Guide: added main \"$@\", scoped integers with local -i, and quoted expansions.",
      "outcome": "In my branch, shellcheck -o all reports 0 warnings and all 10 Bats tests pass. Submitted PR #95 for review."
    },
    "level2": {
      "problem_narrative": "The reference solution <code>exercises/practice/diamond/.meta/example.sh</code> used unscoped global variables, lacked a <code>main \"$@\"</code> entrypoint, and triggered ShellCheck warnings under strict static analysis (<code>shellcheck -o all</code>).",
      "why_matter": "Repository style policies and CI lint checks require reference solutions to pass ShellCheck cleanly and follow the Google Shell Style Guide.",
      "stepper": [
        {"title": "Audit Warnings", "desc": "Ran shellcheck -o all on example.sh and listed each style and scoping issue."},
        {"title": "Wrap Entrypoint", "desc": "Moved top-level execution into main \"$@\" and scoped integer variables with local -i."},
        {"title": "Quote Expansions", "desc": "Added double quotes around parameter expansions to prevent word splitting."},
        {"title": "Validate Compliance", "desc": "Confirmed 0 warnings under shellcheck -o all and ran all 10 Bats tests."}
      ],
      "changes": "I refactored <code>exercises/practice/diamond/.meta/example.sh</code> into modular functions with a <code>main \"$@\"</code> entrypoint, explicit input validation, and local variable scoping, and documented the changes in <code>work/R05-T054/findings.md</code>.",
      "outcome": "I verified in my branch that <code>shellcheck -o all</code> reports 0 warnings and all 10 diamond Bats tests pass, and submitted PR #95 for review.",
      "verifications": [
        {"name": "Linting (ShellCheck)", "desc": "shellcheck -o all exercises/practice/diamond/.meta/example.sh reported 0 warnings.", "status": "Passed"},
        {"name": "Automated Tests", "desc": "bin/validate_one_exercise exercises/practice/diamond passed 10/10 Bats tests.", "status": "Passed"},
        {"name": "Style Verification", "desc": "Confirmed main \"$@\" entrypoint, two-space indentation, and local scoping.", "status": "Passed"},
        {"name": "Configlet Lint", "desc": "bin/configlet lint passed with 0 errors.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "exercises/practice/diamond/.meta/example.sh |  77 ++++++++++++++---------\nwork/R05-T054/findings.md                    |  59 ++++++++++++++++++++++\n2 files changed, 136 insertions(+), 59 deletions(-)",
      "tech_rationale": "Using local -i keeps integer variables scoped to their functions and enforces arithmetic context without leaking globals.",
      "commands": "$ shellcheck -o all exercises/practice/diamond/.meta/example.sh\n# (exited 0, no output)\n$ bin/validate_one_exercise exercises/practice/diamond\n# 1..10 ok - all passed\n$ bin/configlet lint"
    }
  },
  {
    "id": "R05-T055",
    "exercise": "prime-factors",
    "title": "Speed up prime-factors example solution",
    "category": "performance",
    "type_label": "Performance",
    "pr": "https://github.com/S-AI-Projects/bash/pull/96",
    "pr_num": "96",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T055",
    "files": "3 files changed (+113 / -13)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/55",
    "issue_num": "55",
    "level1": {
      "problem": "The prime-factors reference solution tested every sequential integer divisor (2, 3, 4, 5, 6...), performing redundant modulo checks on even numbers above 2.",
      "action": "I extracted all factors of 2 first, then stepped odd candidate divisors by 2 (p += 2), halving the trial-division search space.",
      "outcome": "In my branch, benchmark runs showed reduced user CPU time on 901255291 and all 12 Bats tests pass. Submitted PR #96 for review."
    },
    "level2": {
      "problem_narrative": "In <code>exercises/practice/prime-factors/.meta/example.sh</code>, the trial-division loop incremented candidate divisors one by one (<code>p++</code>) up to &radic;n. Because every even integer greater than 2 is composite, checking 4, 6, 8, and so on repeated work unnecessarily.",
      "why_matter": "Each iteration in Bash executes interpreted arithmetic (<code>(( ... ))</code>), so skipping even divisors above 2 cuts the number of candidate checks in half for large inputs.",
      "stepper": [
        {"title": "Analyze Loop", "desc": "Confirmed the original loop checked all even divisors above 2 via p++."},
        {"title": "Extract Factor 2", "desc": "Added an initial while (( n % 2 == 0 )) loop to divide out all factors of 2."},
        {"title": "Step Odd Divisors", "desc": "Started the remaining loop at p=3 with step (( p += 2 )) while (( p * p <= n ))."},
        {"title": "Benchmark & Test", "desc": "Benchmarked with work/R05-T055/fast.sh and verified all 12 Bats tests."}
      ],
      "changes": "I refactored <code>exercises/practice/prime-factors/.meta/example.sh</code> to handle factor 2 separately, step odd divisors by 2 starting at 3, and stop at <code>p * p &gt; n</code>, and added benchmark notes in <code>work/R05-T055/</code>.",
      "outcome": "I verified in my branch that the updated loop halves odd-divisor iterations, reduces user CPU time in the <code>fast.sh</code> benchmark on <code>901255291</code>, and passes all 12 Bats tests with 0 ShellCheck warnings. PR #96 is open for review.",
      "verifications": [
        {"name": "Benchmark Check", "desc": "work/R05-T055/fast.sh showed reduced user CPU time on input 901255291.", "status": "Passed"},
        {"name": "Automated Tests", "desc": "bin/validate_one_exercise exercises/practice/prime-factors passed 12/12 Bats tests.", "status": "Passed"},
        {"name": "Linting (ShellCheck)", "desc": "shellcheck -o all exercises/practice/prime-factors/.meta/example.sh reported 0 warnings.", "status": "Passed"},
        {"name": "Configlet Lint", "desc": "bin/configlet lint passed with 0 errors.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "exercises/practice/prime-factors/.meta/example.sh | 21 ++++++++++----------\nwork/R05-T055/fast.sh                             | 32 ++++++++++++++++++++++++++++++\nwork/R05-T055/findings.md                         | 60 ++++++++++++++++++++++++++++++++++++++\n3 files changed, 113 insertions(+), 13 deletions(-)",
      "tech_rationale": "Any integer n has at most one prime factor greater than sqrt(n). Checking only odd candidates from 3 to sqrt(n) after removing factors of 2 halves arithmetic evaluations without changing mathematical behavior.",
      "commands": "$ time bash work/R05-T055/fast.sh 901255291\n# Measured reduction in user CPU time\n$ bin/validate_one_exercise exercises/practice/prime-factors\n# 1..12 ok - all passed\n$ bin/configlet lint"
    }
  },
  {
    "id": "R05-T056",
    "exercise": "matching-brackets",
    "title": "Document ways to solve matching-brackets",
    "category": "documentation",
    "type_label": "Documentation",
    "pr": "https://github.com/S-AI-Projects/bash/pull/98",
    "pr_num": "98",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T056",
    "files": "8 files changed (+210 / -0)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/56",
    "issue_num": "56",
    "level1": {
      "problem": "The matching-brackets exercise had no .approaches/ documentation, leaving the exercise without documented Bash solution strategies.",
      "action": "I authored two approach guides (an O(n) array stack and repeated pair string removal) with runnable snippets, complexity notes, and config.json UUIDs.",
      "outcome": "In my branch, both snippets validate against test inputs and configlet lint passes. Submitted PR #98 for review."
    },
    "level2": {
      "problem_narrative": "Exercism uses <code>.approaches/</code> directories to present alternative ways to solve an exercise. In this repository, <code>exercises/practice/matching-brackets/</code> had no approach guides comparing stack-based validation with shell string reduction.",
      "why_matter": "Documenting multiple approaches with complexity notes and working snippets gives the exercise complete approach metadata and contrasts algorithmic trade-offs in Bash.",
      "stepper": [
        {"title": "Select Approaches", "desc": "Chose two contrasting strategies: an indexed array stack and repeated pair removal."},
        {"title": "Document Array Stack", "desc": "Wrote array-stack/content.md and snippet.sh showing O(n) push/pop validation."},
        {"title": "Document Pair Removal", "desc": "Wrote repeated-pair-removal/content.md and snippet.sh using ${b//...} expansion."},
        {"title": "Register UUIDs", "desc": "Generated approach UUIDs with configlet uuid and registered them in .approaches/config.json."}
      ],
      "changes": "I added the <code>.approaches/</code> documentation set for <code>matching-brackets</code>, including <code>introduction.md</code>, two strategy guides with code snippets, <code>.approaches/config.json</code> metadata, and notes in <code>work/R05-T056/findings.md</code>.",
      "outcome": "I implemented the approach guides in my branch, verified both code snippets, and confirmed <code>bin/configlet lint</code> and all 20 Bats tests pass. PR #98 is open for upstream review.",
      "verifications": [
        {"name": "Linting (Configlet)", "desc": "bin/configlet lint verified .approaches/config.json schema and UUIDs.", "status": "Passed"},
        {"name": "Manual Verification", "desc": "Both snippet scripts executed against matching-brackets test inputs.", "status": "Passed"},
        {"name": "Documentation Checks", "desc": "Checked headings, code fences, and relative links across markdown files.", "status": "Passed"},
        {"name": "Automated Tests", "desc": "bin/validate_one_exercise exercises/practice/matching-brackets passed 20/20 Bats tests.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "exercises/practice/matching-brackets/.approaches/config.json                    | 18 +++\nexercises/practice/matching-brackets/.approaches/introduction.md                | 28 ++++\nexercises/practice/matching-brackets/.approaches/array-stack/content.md         | 52 +++++++++\nexercises/practice/matching-brackets/.approaches/array-stack/snippet.sh        | 21 ++++\nexercises/practice/matching-brackets/.approaches/repeated-pair-removal/content.md| 48 ++++++++\nexercises/practice/matching-brackets/.approaches/repeated-pair-removal/snippet.sh| 16 +++\nwork/R05-T056/findings.md                                                        | 27 +++\n8 files changed, 210 insertions(+), 0 deletions(-)",
      "tech_rationale": "Contrasting an O(n) time / O(n) space array stack against an O(n^2) worst-case string reduction approach illustrates algorithmic trade-offs in Bash.",
      "commands": "$ bin/configlet lint\n# Checking exercises/practice/matching-brackets/.approaches ... OK\n$ bin/validate_one_exercise exercises/practice/matching-brackets\n# 1..20 ok - all passed"
    }
  },
  {
    "id": "R05-T057",
    "exercise": "acronym",
    "title": "Write instructions.append.md for acronym",
    "category": "documentation",
    "type_label": "Documentation",
    "pr": "https://github.com/S-AI-Projects/bash/pull/99",
    "pr_num": "99",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T057",
    "files": "3 files changed (+145 / -0)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/57",
    "issue_num": "57",
    "level1": {
      "problem": "The acronym exercise lacked Bash-specific instructions.append.md notes covering pathname globbing and word-splitting pitfalls on punctuation.",
      "action": "I authored instructions.append.md explaining set -f (noglob), safe word splitting, and ${var^^} uppercase conversion, plus a verified test script.",
      "outcome": "In my branch, the reference script passes all 9 Bats tests and configlet lint passes. Submitted PR #99 for review."
    },
    "level2": {
      "problem_narrative": "In Bash, unquoted word splitting triggers pathname expansion (globbing) when input strings contain wildcards such as <code>*</code> or <code>?</code>. The <code>acronym</code> exercise had no track-specific <code>instructions.append.md</code> noting these shell behaviors.",
      "why_matter": "Track-specific <code>instructions.append.md</code> files document Bash-specific behavior that is not covered by the shared language-agnostic problem description.",
      "stepper": [
        {"title": "Identify Shell Traps", "desc": "Identified pathname expansion (globbing) and IFS word splitting on punctuation as key Bash nuances."},
        {"title": "Draft Guidance", "desc": "Documented set -f (noglob), punctuation cleanup, and ${var^^} uppercase conversion."},
        {"title": "Verify with Script", "desc": "Wrote work/R05-T057/solution.sh following the guidance and ran it against acronym.bats."},
        {"title": "Lint Docs", "desc": "Checked file placement and formatting with bin/configlet lint."}
      ],
      "changes": "I created <code>exercises/practice/acronym/.docs/instructions.append.md</code> covering globbing prevention, uppercase parameter expansion (<code>${char^^}</code>), and punctuation handling, alongside a reference check in <code>work/R05-T057/solution.sh</code> and notes in <code>work/R05-T057/findings.md</code>.",
      "outcome": "I implemented the documentation in my branch, verified that the test script passes all 9 Bats tests and <code>bin/configlet lint</code> reports 0 errors, and submitted PR #99 for review.",
      "verifications": [
        {"name": "Linting (Configlet)", "desc": "bin/configlet lint verified .docs/instructions.append.md path and schema.", "status": "Passed"},
        {"name": "Automated Tests", "desc": "work/R05-T057/solution.sh and bin/validate_one_exercise passed 9/9 Bats tests.", "status": "Passed"},
        {"name": "Documentation Checks", "desc": "Checked markdown headings, code fences, and formatting with 0 lint errors.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "exercises/practice/acronym/.docs/instructions.append.md | 58 ++++++++++++++++++\nwork/R05-T057/solution.sh                                | 24 +++++++\nwork/R05-T057/findings.md                               | 63 ++++++++++++++++++++\n3 files changed, 145 insertions(+), 0 deletions(-)",
      "tech_rationale": "Enabling set -f disables pathname expansion so tokenized words containing glob characters are treated as literal text rather than filesystem patterns.",
      "commands": "$ bin/configlet lint\n# Checking exercises/practice/acronym/.docs ... OK\n$ bin/validate_one_exercise exercises/practice/acronym\n# 1..9 ok - all passed"
    }
  },
  {
    "id": "R05-T058",
    "exercise": "resistor-color-trio",
    "title": "Fix resistor-color-trio metadata in config.json",
    "category": "bug-fix maintenance",
    "type_label": "Bug Fix &bull; Maintenance",
    "pr": "https://github.com/S-AI-Projects/bash/pull/100",
    "pr_num": "100",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T058",
    "files": "2 files changed (+47 / -0)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/58",
    "issue_num": "58",
    "level1": {
      "problem": "Track-level config.json omitted 'control_flow_loops' from the resistor-color-trio topics array despite its reference solution using loops.",
      "action": "I inspected example.sh to confirm for and while loop usage, checked valid topic keys, and inserted 'control_flow_loops' alphabetically.",
      "outcome": "In my branch, configlet lint and all 8 exercise Bats tests pass. Submitted PR #100 for review."
    },
    "level2": {
      "problem_narrative": "In track-level <code>config.json</code>, the <code>topics</code> array for <code>resistor-color-trio</code> was missing <code>\"control_flow_loops\"</code>, even though the reference solution relies on both a <code>for</code> loop for color-index lookup and a <code>while</code> loop for metric prefix scaling.",
      "why_matter": "Accurate topic tags in <code>config.json</code> keep exercise metadata consistent with the concepts actually used in the track's reference implementation.",
      "stepper": [
        {"title": "Inspect Solution", "desc": "Reviewed example.sh and confirmed it uses both for and while loops."},
        {"title": "Verify Topic Key", "desc": "Checked the Exercism schema to confirm 'control_flow_loops' is the valid topic identifier."},
        {"title": "Update config.json", "desc": "Inserted 'control_flow_loops' into the exercise's topics array in alphabetical order."},
        {"title": "Run Linting & Tests", "desc": "Ran bin/configlet lint and bin/validate_one_exercise to confirm schema and test health."}
      ],
      "changes": "I added <code>\"control_flow_loops\"</code> in alphabetical order to the <code>topics</code> array for <code>resistor-color-trio</code> in <code>config.json</code>, and recorded the verification in <code>work/R05-T058/findings.md</code>.",
      "outcome": "I updated the metadata in my branch, verified that <code>bin/configlet lint</code> and all 8 Bats tests pass, and submitted PR #100 for review.",
      "verifications": [
        {"name": "Linting (Configlet)", "desc": "bin/configlet lint verified config.json schema and alphabetical topic ordering.", "status": "Passed"},
        {"name": "Manual Verification", "desc": "Confirmed 2-space JSON indentation and valid syntax.", "status": "Passed"},
        {"name": "Automated Tests", "desc": "bin/validate_one_exercise exercises/practice/resistor-color-trio passed 8/8 Bats tests.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "config.json               |  1 +\nwork/R05-T058/findings.md | 46 ++++++++++++++++++++++++++++++++++++++++++++++\n2 files changed, 47 insertions(+), 0 deletions(-)",
      "tech_rationale": "Keeping topic arrays alphabetically sorted and aligned with reference-solution techniques satisfies Exercism configlet validation rules.",
      "commands": "$ bin/configlet lint\n# Validating config.json ... OK\n$ bin/validate_one_exercise exercises/practice/resistor-color-trio\n# 1..8 ok - all passed"
    }
  },
  {
    "id": "R05-T059",
    "exercise": "bin/generate_tests",
    "title": "Friendlier generator error",
    "category": "bug-fix maintenance",
    "type_label": "Bug Fix &bull; Tooling",
    "pr": "https://github.com/S-AI-Projects/bash/pull/101",
    "pr_num": "101",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T059",
    "files": "2 files changed (+195 / -1)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/59",
    "issue_num": "59",
    "level1": {
      "problem": "When problem-specifications was missing locally, bin/generate_tests crashed with an unhandled LookupError traceback and had an unused import warning.",
      "action": "I wrapped problem_spec_dir() in try...except LookupError, printed setup instructions to sys.stderr with exit code 1, and cleaned up ruff warnings.",
      "outcome": "In my branch, missing specs exit cleanly with actionable guidance, normal runs exit 0, and ruff passes. Submitted PR #101 for review."
    },
    "level2": {
      "problem_narrative": "Running <code>bin/generate_tests</code> without a local <code>problem-specifications</code> cache caused Python to crash with an unhandled <code>LookupError</code> stack trace. The script also contained an unused <code>import sys</code> flagged by <code>ruff check</code>.",
      "why_matter": "A raw Python traceback hides the straightforward fix—syncing <code>problem-specifications</code>—whereas a clear error message on <code>stderr</code> with a non-zero exit status follows standard CLI behavior.",
      "stepper": [
        {"title": "Reproduce Crash", "desc": "Ran bin/generate_tests with HOME set to an empty temp directory and observed the LookupError traceback."},
        {"title": "Catch LookupError", "desc": "Wrapped problem_spec_dir() in a try...except LookupError block inside main()."},
        {"title": "Add Clear Guidance", "desc": "Wrote remediation instructions to sys.stderr and exited cleanly with status code 1."},
        {"title": "Verify & Lint", "desc": "Tested both missing-spec and normal runs and ran ruff check bin/generate_tests."}
      ],
      "changes": "I updated <code>bin/generate_tests</code> to catch <code>LookupError</code> from <code>problem_spec_dir()</code>, print actionable sync instructions to <code>sys.stderr</code>, and exit with status <code>1</code>, while resolving the unused import warning. Documented in <code>work/R05-T059/findings.md</code>.",
      "outcome": "I verified in my branch that missing specifications trigger a clean exit code <code>1</code> without a traceback, normal generation exits <code>0</code>, and <code>ruff check</code> reports 0 errors. PR #101 is open for review.",
      "verifications": [
        {"name": "Manual Verification (Error Path)", "desc": "HOME=$(mktemp -d) bin/generate_tests printed clean guidance and exited 1.", "status": "Passed"},
        {"name": "Test Generation (Normal Path)", "desc": "bin/generate_tests --no-pull bob ran normally and exited 0.", "status": "Passed"},
        {"name": "Linting (Ruff)", "desc": "python3 -m ruff check bin/generate_tests passed with 0 errors.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "bin/generate_tests         | 18 +++++++++++++++---\nwork/R05-T059/findings.md  | 177 +++++++++++++++++++++++++++++++++++++++++++++\n2 files changed, 195 insertions(+), 1 deletion(-)",
      "tech_rationale": "Sending error output to sys.stderr and returning exit status 1 conforms to Unix CLI conventions and avoids passing Python tracebacks to callers.",
      "commands": "$ HOME=$(mktemp -d) bin/generate_tests bob\n# Error: Could not find problem specifications directory.\n# Run 'bin/configlet sync' or clone problem-specifications ...\n# (exited 1 with zero traceback)\n$ python3 -m ruff check bin/generate_tests\n# All checks passed!"
    }
  },
  {
    "id": "R05-T060",
    "exercise": "piecing-it-together",
    "title": "Add missing piecing-it-together exercise to the Bash track",
    "category": "new-feature tests documentation",
    "type_label": "New Exercise &bull; Full Port",
    "pr": "https://github.com/S-AI-Projects/bash/pull/102",
    "pr_num": "102",
    "pr_status": "Open · Awaiting Review",
    "branch": "student/e26b07f1068/R05-T060",
    "files": "11 files changed (+1,173 / -2)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/60",
    "issue_num": "60",
    "level1": {
      "problem": "The piecing-it-together exercise existed in canonical Exercism specifications but had not yet been ported to the Bash track.",
      "action": "I ported the full exercise: starter stub, integer-constraint reference solution, Jinja2 template, 22 generated Bats tests, docs, and config.json entry.",
      "outcome": "In my branch, all 22 Bats tests pass with 0 ShellCheck warnings and configlet lint passes. Submitted PR #102 for review."
    },
    "level2": {
      "problem_narrative": "The Bash track lacked an implementation of <code>piecing-it-together</code>, an arithmetic puzzle exercise that deduces valid grid dimensions from piece counts, border counts, and aspect ratios. Porting a canonical exercise requires setting up the stub, reference solution, test template, generated Bats suite, documentation, and track registration.",
      "why_matter": "Porting missing canonical exercises keeps the Bash track aligned with shared Exercism problem-specifications and adds test coverage for integer constraint solving and contradiction detection in Bash.",
      "stepper": [
        {"title": "Sync Specifications", "desc": "Fetched canonical test cases and problem instructions from problem-specifications."},
        {"title": "Implement Solution", "desc": "Built example.sh using integer arithmetic to solve dimension constraints and detect contradictions."},
        {"title": "Generate Bats Suite", "desc": "Created template.j2 and generated piecing_it_together.bats with 22 test cases."},
        {"title": "Add Docs & Config", "desc": "Added instructions.md, introduction.md, tests.toml, exercise config.json, and track registration."}
      ],
      "changes": "I ported <code>exercises/practice/piecing-it-together/</code> including the starter script, reference solution, Jinja2 template, 22 generated Bats tests, documentation files, and track registration in <code>config.json</code>, with design notes in <code>work/R05-T060/findings.md</code>.",
      "outcome": "I completed the exercise port in my branch, verified that all 22 generated Bats tests pass with 0 ShellCheck warnings and clean <code>bin/configlet lint</code> output, and submitted PR #102 for review.",
      "verifications": [
        {"name": "Test Generation", "desc": "bin/generate_tests piecing-it-together generated 22 Bats tests cleanly.", "status": "Passed"},
        {"name": "Automated Tests", "desc": "bin/validate_one_exercise exercises/practice/piecing-it-together passed 22/22 Bats tests.", "status": "Passed"},
        {"name": "Linting (ShellCheck)", "desc": "shellcheck -o all on stub and example.sh reported 0 warnings.", "status": "Passed"},
        {"name": "Linting (Configlet)", "desc": "bin/configlet lint verified exercise metadata and global config.json.", "status": "Passed"}
      ]
    },
    "level3": {
      "files_modified": "exercises/practice/piecing-it-together/piecing_it_together.sh      |  12 ++\nexercises/practice/piecing-it-together/.meta/example.sh          | 148 +++++++++++++++++++\nexercises/practice/piecing-it-together/.meta/template.j2         |  43 ++++++\nexercises/practice/piecing-it-together/piecing_it_together.bats  | 182 +++++++++++++++++++++++\nexercises/practice/piecing-it-together/.docs/instructions.md     |  39 +++++\nexercises/practice/piecing-it-together/.docs/introduction.md     |  16 ++\nexercises/practice/piecing-it-together/.meta/config.json         |  28 ++++\nexercises/practice/piecing-it-together/.meta/tests.toml          |  89 +++++++++++\nconfig.json                                                      |  18 +++\nwork/R05-T060/findings.md                                        | 600 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++\n11 files changed, 1,173 insertions(+), 2 deletions(-)",
      "tech_rationale": "Solving the quadratic integer bounds in pure Bash arithmetic finds valid row/column pairs while rejecting non-integer dimensions or inconsistent constraints.",
      "commands": "$ bin/generate_tests piecing-it-together\n$ bin/validate_one_exercise exercises/practice/piecing-it-together\n# 1..22\n# ok 1 single piece puzzle\n# ... 22 tests, 0 failures\n$ bin/configlet lint"
    }
  }
]

def build_card(t, is_standalone=False, card_prefix=""):
  p = t['level1']
  s = t['level2']
  l3 = t['level3']

  verif_html = ""
  for v in s['verifications']:
    verif_html += f"""
              <div class="verification-item">
                <div class="verification-left">
                  <span class="verification-name">{v['name']}</span>
                  <span class="verification-desc">{v['desc']}</span>
                </div>
                <span class="verification-badge badge-passed">{v['status']}</span>
              </div>"""

  stepper_html = ""
  for i, step in enumerate(s['stepper'], 1):
    stepper_html += f"""
          <div class="stepper-item">
            <span class="stepper-num">STEP 0{i}</span>
            <span class="stepper-title">{step['title']}</span>
            <span class="stepper-desc">{step['desc']}</span>
          </div>"""

  exercise_meta = f'<span class="task-meta-item"><strong>Exercise:</strong> <code>{t["exercise"]}</code></span>' if t.get('exercise') else ''

  standalone_link = ""
  if not is_standalone:
    standalone_link = f"""
        <a href="{card_prefix}{t['id']}.html" class="btn btn-secondary btn-sm">
          <svg width="14" height="14" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
          Read Full Case Study
        </a>"""

  return f"""
        <!-- {t['id']} -->
        <article class="task-card" id="{t['id']}" data-category="{t['category']}">
          <!-- Header -->
          <div class="task-header">
            <div class="task-header-row">
              <span class="task-id-badge">{t['id']}</span>
              <div class="task-badges">
                <span class="type-badge">{t['type_label']}</span>
                <span class="status-badge-open">
                  <span class="status-dot-pulse"></span> {t['pr_status']}
                </span>
              </div>
            </div>
            <h2 class="task-title">{t['title']}</h2>
            <div class="task-meta-bar">
              <span class="task-meta-item">
                <strong>Pull Request:</strong> <a href="{t['pr']}" target="_blank" rel="noopener noreferrer">#{t['pr_num']}</a>
              </span>
              <span class="task-meta-item">
                <strong>Issue:</strong> <a href="{t['issue']}" target="_blank" rel="noopener noreferrer">#{t['issue_num']}</a>
              </span>
              {exercise_meta}
            </div>
          </div>

          <!-- Level 1: 10-Second Summary Banner -->
          <div class="task-summary-banner">
            <div class="summary-step">
              <span class="summary-step-label label-problem">Problem</span>
              <p class="summary-step-content">{p['problem']}</p>
            </div>
            <div class="summary-step">
              <span class="summary-step-label label-action">Action</span>
              <p class="summary-step-content">{p['action']}</p>
            </div>
            <div class="summary-step">
              <span class="summary-step-label label-outcome">Outcome</span>
              <p class="summary-step-content">{p['outcome']}</p>
            </div>
          </div>

          <!-- Level 2: 30-Second Walkthrough Body -->
          <div class="task-body">
            <div class="story-section">
              <div class="story-heading">
                <span class="story-heading-dot"></span>
                What was the problem?
              </div>
              <p class="story-text">{s['problem_narrative']}</p>
            </div>

            <div class="story-section">
              <div class="story-heading">
                <span class="story-heading-dot"></span>
                Why did this matter?
              </div>
              <p class="story-text">{s['why_matter']}</p>
            </div>

            <div class="story-section">
              <div class="story-heading">
                <span class="story-heading-dot"></span>
                How I investigated it
              </div>
              <div class="investigation-stepper">{stepper_html}
              </div>
            </div>

            <div class="story-section">
              <div class="story-heading">
                <span class="story-heading-dot"></span>
                What I changed
              </div>
              <p class="story-text">{s['changes']}</p>
            </div>

            <div class="story-section">
              <div class="story-heading">
                <span class="story-heading-dot"></span>
                Outcome &amp; Status
              </div>
              <p class="story-text">{s['outcome']}</p>
            </div>

            <div class="story-section">
              <div class="story-heading">
                <span class="story-heading-dot"></span>
                Validation Checklist
              </div>
              <div class="verification-list">{verif_html}
              </div>
            </div>

            <!-- Level 3: Expandable Technical Deep Dive -->
            <details class="task-technical-details" {"open" if is_standalone else ""}>
              <summary class="tech-details-summary">
                <div class="summary-left">
                  <svg width="16" height="16" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4"/></svg>
                  <span>Explore Technical Details &amp; Validation Evidence</span>
                </div>
                <span class="summary-arrow">&darr;</span>
              </summary>
              <div class="tech-details-content">
                <div class="tech-field">
                  <span class="tech-field-title">Branch &amp; Scope Metadata</span>
                  <div class="tech-meta-grid">
                    <div class="tech-meta-box">
                      <span class="tech-meta-label">Branch</span>
                      <span class="tech-meta-value">{t['branch']}</span>
                    </div>
                    <div class="tech-meta-box">
                      <span class="tech-meta-label">Diff Summary</span>
                      <span class="tech-meta-value">{t['files']}</span>
                    </div>
                    <div class="tech-meta-box">
                      <span class="tech-meta-label">PR Status</span>
                      <span class="tech-meta-value">{t['pr_status']}</span>
                    </div>
                  </div>
                </div>
                <div class="tech-field">
                  <span class="tech-field-title">Files Changed</span>
                  <pre class="tech-code-block"><code>{l3['files_modified']}</code></pre>
                </div>
                <div class="tech-field">
                  <span class="tech-field-title">Technical Rationale</span>
                  <p class="story-text" style="font-size: 0.875rem;">{l3['tech_rationale']}</p>
                </div>
                <div class="tech-field">
                  <span class="tech-field-title">Commands Executed &amp; Recorded Output</span>
                  <pre class="tech-code-block"><code>{l3['commands']}</code></pre>
                </div>
              </div>
            </details>
          </div>

          <!-- Footer -->
          <div class="task-footer">
            <div style="display: flex; gap: 0.75rem; align-items: center; flex-wrap: wrap;">{standalone_link}
              <span style="font-size: 0.85rem; color: var(--text-muted);">Related Issue: <a href="{t['issue']}" target="_blank" rel="noopener noreferrer">#{t['issue_num']}</a></span>
            </div>
            <a href="{t['pr']}" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">
              View Pull Request #{t['pr_num']}
              <svg width="14" height="14" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
            </a>
          </div>
        </article>"""

def generate_index_html(rel_prefix=".."):
  card_prefix = "contributions/" if rel_prefix == "." else ""
  cards_html = "\n".join(build_card(t, card_prefix=card_prefix) for t in TASKS_DATA)

  # Check relative prefix for links
  home_link = f"{rel_prefix}/index.html" if rel_prefix != "." else "index.html"
  skills_link = f"{rel_prefix}/skills/index.html" if rel_prefix != "." else "skills/index.html"
  contrib_link = f"{rel_prefix}/contributions/index.html" if rel_prefix != "." else "contributions/index.html"
  projects_link = f"{rel_prefix}/projects/index.html" if rel_prefix != "." else "projects/index.html"
  edu_link = f"{rel_prefix}/education-achievements/index.html" if rel_prefix != "." else "education-achievements/index.html"
  contact_link = f"{rel_prefix}/contact/index.html" if rel_prefix != "." else "contact/index.html"
  css_path = f"{rel_prefix}/assets/css/style.css" if rel_prefix != "." else "assets/css/style.css"
  js_path = f"{rel_prefix}/assets/js/main.js" if rel_prefix != "." else "assets/js/main.js"

  html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>S&amp;AI Open-Source Contributions — Harshit Dhablia</title>
  <meta name="description" content="Verified engineering record of 10 open-source pull requests contributed to S-AI-Projects/bash by Harshit Dhablia — with 3-level progressive disclosure, problem analysis, diffs, and Bats test validation.">
  <script>
    (function() {{
      try {{
        var theme = localStorage.getItem('portfolio-theme') || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
        document.documentElement.setAttribute('data-theme', theme);
      }} catch (e) {{}}
    }})();
  </script>
  <link rel="stylesheet" href="{css_path}?v=3.5">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700;800&display=swap" rel="stylesheet">
</head>
<body>

  <!-- Shared Header -->
  <header class="site-header">
    <div class="header-container">
      <a href="{home_link}" class="brand-link">
        <div class="brand-logo-icon"><svg width="26" height="26" viewBox="0 0 26 26" fill="none" xmlns="http://www.w3.org/2000/svg"><text x="1" y="20" font-family="'Courier New', Courier, monospace" font-size="13" font-weight="900" fill="rgba(255,255,255,0.75)">&lt;</text><text x="8" y="20" font-family="'Courier New', Courier, monospace" font-size="16" font-weight="900" fill="#ffffff">H</text><text x="19" y="20" font-family="'Courier New', Courier, monospace" font-size="13" font-weight="900" fill="rgba(255,255,255,0.75)">/&gt;</text></svg></div>
        <div class="brand-text">
          <span class="brand-name">Harshit<span class="brand-dot">.dev</span></span>
          <span class="brand-subtitle">Harshit Dhablia &bull; Portfolio</span>
        </div>
      </a>

      <!-- Desktop Navigation -->
      <nav class="desktop-nav" aria-label="Main Navigation">
        <a href="{home_link}" class="nav-link">About Me</a>
        <a href="{skills_link}" class="nav-link">Skills</a>
        <a href="{contrib_link}" class="nav-link active">S&amp;AI Contributions</a>
        <a href="{projects_link}" class="nav-link">Projects</a>
        <a href="{edu_link}" class="nav-link">Education &amp; Achievements</a>
        <a href="{contact_link}" class="nav-link">Contact</a>
        <button id="theme-toggle-btn" class="theme-toggle-btn" aria-label="Switch to dark mode" title="Switch to dark mode" type="button">
          <svg class="theme-icon-moon" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/></svg>
          <svg class="theme-icon-sun" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
        </button>
      </nav>

      <!-- Mobile Controls (Theme Toggle + Hamburger) -->
      <div class="mobile-header-controls">
        <button class="theme-toggle-btn theme-toggle-btn-mobile" aria-label="Switch to dark mode" title="Switch to dark mode" type="button">
          <svg class="theme-icon-moon" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/></svg>
          <svg class="theme-icon-sun" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
        </button>
        <button id="mobile-menu-btn" class="mobile-menu-btn" aria-label="Toggle navigation menu" aria-expanded="false">
          <svg width="22" height="22" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>
      </div>
    </div>

    <!-- Mobile Drawer -->
    <div id="mobile-nav-drawer" class="mobile-nav-drawer">
      <a href="{home_link}" class="nav-link">About Me</a>
      <a href="{skills_link}" class="nav-link">Skills</a>
      <a href="{contrib_link}" class="nav-link active">S&amp;AI Contributions</a>
      <a href="{projects_link}" class="nav-link">Projects</a>
      <a href="{edu_link}" class="nav-link">Education &amp; Achievements</a>
      <a href="{contact_link}" class="nav-link">Contact</a>
      <div class="mobile-drawer-footer">
        <button class="mobile-drawer-theme-btn theme-toggle-btn" type="button">
          <svg class="theme-icon-moon" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/></svg>
          <svg class="theme-icon-sun" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
          <span class="theme-toggle-label">Dark Mode</span>
        </button>
      </div>
    </div>
  </header>

  <!-- Main Content -->
  <main class="page-wrapper">
    <div class="content-container">

      <!-- Page Header -->
      <header class="page-header">
        <div class="page-category-badge">SECTION 03 &bull; OPEN-SOURCE VERIFIED RECORD</div>
        <h1 class="page-title">S&amp;AI Open-Source Contributions</h1>
        <p class="page-description">
          A transparent, verified engineering record of 10 pull requests submitted to <a href="https://github.com/S-AI-Projects/bash" target="_blank" rel="noopener noreferrer"><strong>S-AI-Projects/bash</strong></a> &mdash; the Exercism Bash track used at Newton School of Technology. Each case study documents the problem, why it mattered, investigation steps, branch changes, and recorded validation results.
        </p>
      </header>

      <!-- 4-Card Project Context Panel -->
      <section class="project-context-grid" aria-label="Project Context">
        <div class="context-card">
          <div class="context-card-header">
            <div class="context-icon-wrap icon-blue">
              <svg width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0l-7-7m7 7l-7 7"/></svg>
            </div>
            <h3 class="context-title">What is this project?</h3>
          </div>
          <p class="context-body">
            <strong>S-AI-Projects/bash</strong> is the academic fork of the Exercism Bash track used for systems programming and automated testing coursework at Newton School of Technology.
          </p>
        </div>

        <div class="context-card">
          <div class="context-card-header">
            <div class="context-icon-wrap icon-cyan">
              <svg width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>
            </div>
            <h3 class="context-title">What did I contribute?</h3>
          </div>
          <p class="context-body">
            I implemented and submitted <strong>10 individual pull requests</strong> (R05-T051 through R05-T060) under student ID <code>e26b07f1068</code>. All 10 PRs are verified locally and currently <strong>Open</strong> awaiting upstream review.
          </p>
        </div>

        <div class="context-card">
          <div class="context-card-header">
            <div class="context-icon-wrap icon-green">
              <svg width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4"/></svg>
            </div>
            <h3 class="context-title">What types of problems?</h3>
          </div>
          <p class="context-body">
            Canonical spec parity, Jinja2 automated test templates, mutation testing harnesses, Google Shell Style Guide refactoring, O(&radic;n) prime-factor optimization, CLI error handling, and a full exercise port.
          </p>
        </div>

        <div class="context-card">
          <div class="context-card-header">
            <div class="context-icon-wrap icon-purple">
              <svg width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z"/></svg>
            </div>
            <h3 class="context-title">How to explore tasks?</h3>
          </div>
          <p class="context-body">
            Structured in <strong>3 progressive levels</strong>: scan the 10-second Problem&ndash;Action&ndash;Outcome summary, read the 30-second walkthrough and validation checklist, or expand technical details for diffs and commands.
          </p>
        </div>
      </section>

      <!-- Stats Bar -->
      <div class="contributions-stats-bar">
        <div class="stat-box">
          <div class="stat-number">10</div>
          <div class="stat-label">Tasks Completed</div>
        </div>
        <div class="stat-box">
          <div class="stat-number">10</div>
          <div class="stat-label">Pull Requests Submitted</div>
        </div>
        <div class="stat-box">
          <div class="stat-number">10</div>
          <div class="stat-label">Open &bull; Awaiting Review</div>
        </div>
        <div class="stat-box">
          <div class="stat-number">100%</div>
          <div class="stat-label">Local Validation Pass Rate</div>
        </div>
      </div>

      <!-- Search & Filters -->
      <div class="controls-bar">
        <div class="search-input-wrap">
          <svg class="search-icon" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
          </svg>
          <input type="text" id="pr-search-input" class="search-input" placeholder="Search tasks by ID (e.g. R05-T051), exercise name, or keyword...">
        </div>

        <div class="filter-pills">
          <button class="filter-pill active" data-filter="all">All (10)</button>
          <button class="filter-pill" data-filter="bug-fix">Bug Fix</button>
          <button class="filter-pill" data-filter="tests">Tests</button>
          <button class="filter-pill" data-filter="performance">Performance</button>
          <button class="filter-pill" data-filter="documentation">Documentation</button>
          <button class="filter-pill" data-filter="maintenance">Maintenance</button>
          <button class="filter-pill" data-filter="new-feature">New Exercise</button>
        </div>
      </div>

      <div style="font-size: 0.875rem; color: var(--text-muted); margin-bottom: 1.25rem;">
        Showing <span id="visible-pr-count" style="font-weight: 700; color: var(--text-primary);">10</span> of 10 tasks.
      </div>

      <!-- Contribution Cards Container -->
      <div id="tasks-container">
{cards_html}
        <div id="no-tasks-message" style="display: none; padding: 3rem 1.5rem; text-align: center; background: #ffffff; border: 1px solid var(--border-subtle); border-radius: var(--radius-md); margin-top: 1rem;">
          <p style="font-weight: 700; color: var(--text-primary); margin-bottom: 0.5rem;">No contributions found matching your criteria</p>
          <p style="font-size: 0.9rem; color: var(--text-muted);">Try searching for a different task ID (e.g. R05-T051), exercise name (e.g. knapsack), or select "All".</p>
        </div>
      </div>

    </div>
  </main>

  <!-- Shared Footer -->
  <footer class="site-footer">
    <div class="footer-container">
      <div class="footer-left">
        <div class="footer-brand">
          <div class="footer-logo-icon"><svg width="22" height="22" viewBox="0 0 26 26" fill="none" xmlns="http://www.w3.org/2000/svg"><text x="1" y="20" font-family="'Courier New', Courier, monospace" font-size="13" font-weight="900" fill="rgba(255,255,255,0.75)">&lt;</text><text x="8" y="20" font-family="'Courier New', Courier, monospace" font-size="16" font-weight="900" fill="#ffffff">H</text><text x="19" y="20" font-family="'Courier New', Courier, monospace" font-size="13" font-weight="900" fill="rgba(255,255,255,0.75)">/&gt;</text></svg></div>
          <div>
            <div class="footer-title">Harshit Dhablia — Portfolio</div>
            <div class="footer-desc">B.Tech CSE (AI &amp; ML) &bull; Newton School of Technology &bull; 2026&ndash;2030</div>
          </div>
        </div>
      </div>
      <div class="footer-links">
        <a href="https://github.com/Harshit7791" target="_blank" rel="noopener noreferrer" class="footer-link">GitHub</a>
        <a href="https://www.linkedin.com/in/harshit-dhablia-49512236b/" target="_blank" rel="noopener noreferrer" class="footer-link">LinkedIn</a>
        <a href="mailto:harshitdhablia777@gmail.com" class="footer-link">Email</a>
        <a href="{contact_link}" class="footer-link">Contact</a>
      </div>
    </div>
  </footer>

  <script src="{js_path}?v=3.5"></script>
</body>
</html>
"""
  return html

def generate_standalone_page(task_index):
  t = TASKS_DATA[task_index]
  prev_t = TASKS_DATA[task_index - 1] if task_index > 0 else None
  next_t = TASKS_DATA[task_index + 1] if task_index < len(TASKS_DATA) - 1 else None

  card_html = build_card(t, is_standalone=True)

  prev_link = f'<a href="{prev_t["id"]}.html" class="case-study-nav-btn">&larr; Previous: {prev_t["id"]}</a>' if prev_t else '<span class="case-study-nav-btn disabled">&larr; First Task</span>'
  next_link = f'<a href="{next_t["id"]}.html" class="case-study-nav-btn">Next: {next_t["id"]} &rarr;</a>' if next_t else '<span class="case-study-nav-btn disabled">Last Task &rarr;</span>'

  html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{t['id']} Case Study — Harshit Dhablia S&amp;AI Contributions</title>
  <meta name="description" content="Detailed engineering case study for {t['id']} ({t['title']}) authored by Harshit Dhablia on S-AI-Projects/bash. Full problem breakdown, investigation steps, branch changes, and validation evidence.">
  <script>
    (function() {{
      try {{
        var theme = localStorage.getItem('portfolio-theme') || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
        document.documentElement.setAttribute('data-theme', theme);
      }} catch (e) {{}}
    }})();
  </script>
  <link rel="stylesheet" href="../assets/css/style.css?v=3.5">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600;700;800&display=swap" rel="stylesheet">
</head>
<body>

  <!-- Shared Header -->
  <header class="site-header">
    <div class="header-container">
      <a href="../index.html" class="brand-link">
        <div class="brand-logo-icon"><svg width="26" height="26" viewBox="0 0 26 26" fill="none" xmlns="http://www.w3.org/2000/svg"><text x="1" y="20" font-family="'Courier New', Courier, monospace" font-size="13" font-weight="900" fill="rgba(255,255,255,0.75)">&lt;</text><text x="8" y="20" font-family="'Courier New', Courier, monospace" font-size="16" font-weight="900" fill="#ffffff">H</text><text x="19" y="20" font-family="'Courier New', Courier, monospace" font-size="13" font-weight="900" fill="rgba(255,255,255,0.75)">/&gt;</text></svg></div>
        <div class="brand-text">
          <span class="brand-name">Harshit<span class="brand-dot">.dev</span></span>
          <span class="brand-subtitle">Harshit Dhablia &bull; Portfolio</span>
        </div>
      </a>

      <!-- Desktop Navigation -->
      <nav class="desktop-nav" aria-label="Main Navigation">
        <a href="../index.html" class="nav-link">About Me</a>
        <a href="../skills/index.html" class="nav-link">Skills</a>
        <a href="../contributions/index.html" class="nav-link active">S&amp;AI Contributions</a>
        <a href="../projects/index.html" class="nav-link">Projects</a>
        <a href="../education-achievements/index.html" class="nav-link">Education &amp; Achievements</a>
        <a href="../contact/index.html" class="nav-link">Contact</a>
        <button id="theme-toggle-btn" class="theme-toggle-btn" aria-label="Switch to dark mode" title="Switch to dark mode" type="button">
          <svg class="theme-icon-moon" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/></svg>
          <svg class="theme-icon-sun" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
        </button>
      </nav>

      <!-- Mobile Controls (Theme Toggle + Hamburger) -->
      <div class="mobile-header-controls">
        <button class="theme-toggle-btn theme-toggle-btn-mobile" aria-label="Switch to dark mode" title="Switch to dark mode" type="button">
          <svg class="theme-icon-moon" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/></svg>
          <svg class="theme-icon-sun" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
        </button>
        <button id="mobile-menu-btn" class="mobile-menu-btn" aria-label="Toggle navigation menu" aria-expanded="false">
          <svg width="22" height="22" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 12h16M4 18h16"/>
          </svg>
        </button>
      </div>
    </div>

    <!-- Mobile Drawer -->
    <div id="mobile-nav-drawer" class="mobile-nav-drawer">
      <a href="../index.html" class="nav-link">About Me</a>
      <a href="../skills/index.html" class="nav-link">Skills</a>
      <a href="../contributions/index.html" class="nav-link active">S&amp;AI Contributions</a>
      <a href="../projects/index.html" class="nav-link">Projects</a>
      <a href="../education-achievements/index.html" class="nav-link">Education &amp; Achievements</a>
      <a href="../contact/index.html" class="nav-link">Contact</a>
      <div class="mobile-drawer-footer">
        <button class="mobile-drawer-theme-btn theme-toggle-btn" type="button">
          <svg class="theme-icon-moon" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z"/></svg>
          <svg class="theme-icon-sun" width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"/></svg>
          <span class="theme-toggle-label">Dark Mode</span>
        </button>
      </div>
    </div>
  </header>

  <!-- Main Content -->
  <main class="page-wrapper">
    <div class="content-container">

      <!-- Breadcrumbs -->
      <nav class="case-study-breadcrumb" aria-label="Breadcrumb">
        <a href="../index.html">Home</a>
        <span class="breadcrumb-separator">/</span>
        <a href="index.html">S&amp;AI Contributions</a>
        <span class="breadcrumb-separator">/</span>
        <span class="breadcrumb-current">{t['id']}</span>
      </nav>

      <!-- Back Link -->
      <div style="margin-bottom: 1.5rem;">
        <a href="index.html" class="btn btn-secondary btn-sm" style="display: inline-flex; align-items: center; gap: 0.4rem;">
          <svg width="14" height="14" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"/></svg>
          Back to all contributions
        </a>
      </div>

      <!-- Main Case Study Container -->
      <div class="standalone-case-study">
{card_html}
      </div>

      <!-- Prev / Next Navigation -->
      <nav class="case-study-nav" aria-label="Task Navigation">
        {prev_link}
        <a href="index.html" class="case-study-nav-btn">All Tasks (10)</a>
        {next_link}
      </nav>

    </div>
  </main>

  <!-- Shared Footer -->
  <footer class="site-footer">
    <div class="footer-container">
      <div class="footer-left">
        <div class="footer-brand">
          <div class="footer-logo-icon"><svg width="22" height="22" viewBox="0 0 26 26" fill="none" xmlns="http://www.w3.org/2000/svg"><text x="1" y="20" font-family="'Courier New', Courier, monospace" font-size="13" font-weight="900" fill="rgba(255,255,255,0.75)">&lt;</text><text x="8" y="20" font-family="'Courier New', Courier, monospace" font-size="16" font-weight="900" fill="#ffffff">H</text><text x="19" y="20" font-family="'Courier New', Courier, monospace" font-size="13" font-weight="900" fill="rgba(255,255,255,0.75)">/&gt;</text></svg></div>
          <div>
            <div class="footer-title">Harshit Dhablia — Portfolio</div>
            <div class="footer-desc">B.Tech CSE (AI &amp; ML) &bull; Newton School of Technology &bull; 2026&ndash;2030</div>
          </div>
        </div>
      </div>
      <div class="footer-links">
        <a href="https://github.com/Harshit7791" target="_blank" rel="noopener noreferrer" class="footer-link">GitHub</a>
        <a href="https://www.linkedin.com/in/harshit-dhablia-49512236b/" target="_blank" rel="noopener noreferrer" class="footer-link">LinkedIn</a>
        <a href="mailto:harshitdhablia777@gmail.com" class="footer-link">Email</a>
        <a href="../contact/index.html" class="footer-link">Contact</a>
      </div>
    </div>
  </footer>

  <script src="../assets/js/main.js?v=3.5"></script>
</body>
</html>
"""
  return html

def main():
  root = os.path.dirname(os.path.abspath(__file__))

  # 1. Generate contributions/index.html
  contrib_index_path = os.path.join(root, 'contributions', 'index.html')
  with open(contrib_index_path, 'w', encoding='utf-8') as f:
    f.write(generate_index_html(rel_prefix=".."))
  print(f"Generated: {contrib_index_path}")

  # 2. Generate root contributions.html
  root_contrib_path = os.path.join(root, 'contributions.html')
  with open(root_contrib_path, 'w', encoding='utf-8') as f:
    f.write(generate_index_html(rel_prefix="."))
  print(f"Generated: {root_contrib_path}")

  # 3. Generate standalone task pages
  for i, task in enumerate(TASKS_DATA):
    page_path = os.path.join(root, 'contributions', f"{task['id']}.html")
    with open(page_path, 'w', encoding='utf-8') as f:
      f.write(generate_standalone_page(i))
    print(f"Generated: {page_path}")

  print("All contributions pages generated successfully!")

if __name__ == '__main__':
  main()
