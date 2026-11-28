#!/usr/bin/env python3
"""
Generate complete redesigned S&AI Contributions pages:
1. contributions/index.html
2. contributions.html (root mirror)
3. contributions/R05-T051.html through R05-T060.html (standalone case study pages)
"""
import os
import json

TASKS_DATA = [
  {
    "id": "R05-T051",
    "exercise": "knapsack",
    "title": "Resolve unexplained exclusion of 'no items' in knapsack",
    "category": "bug-fix tests documentation",
    "type_label": "Bug Fix &bull; Tests",
    "pr": "https://github.com/S-AI-Projects/bash/pull/92",
    "pr_num": "92",
    "branch": "student/e26b07f1068/R05-T051",
    "files": "2 (+130 / -1)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/6",
    "issue_num": "6",
    "level1": {
      "problem": "The canonical test case 'no items' was marked with include = false in tests.toml without explanation, causing ambiguity about test coverage completeness.",
      "action": "Investigated upstream problem-specifications history, validated example.sh handles empty item arrays cleanly, and removed the redundant exclusion flag.",
      "outcome": "Synchronized track with upstream specifications, regenerated knapsack.bats with zero unexpected diffs, and passed all 8 Bats tests."
    },
    "level2": {
      "problem_narrative": "The Exercism Bash track configuration file <code>exercises/practice/knapsack/.meta/tests.toml</code> contained an unjustified <code>include = false</code> flag on UUID <code>a4d7d2f0-ad8a-460c-86f3-88ba709d41a7</code> ('no items'). This led reviewers and contributors to wonder whether the Bash reference solution was unable to handle zero-item edge cases.",
      "why_matter": "In upstream Exercism tracks, unexplained test exclusions lead to technical debt, degraded test suite parity across language tracks, and confusion for student learners who compare Bash behavior with other track implementations.",
      "stepper": [
        {"title": "Identify Exclusion", "desc": "Found unexplained include = false in tests.toml on UUID a4d7d2f0."},
        {"title": "Inspect Spec History", "desc": "Discovered upstream problem-specifications had two UUIDs for 'no items': legacy {} vs modern []."},
        {"title": "Test Reference Script", "desc": "Ran example.sh against empty item inputs; verified Bash handled it returning 0 cleanly."},
        {"title": "Resolve & Document", "desc": "Removed the exclusion flag, re-synced generator, and authored findings.md."}
      ],
      "changes": "Removed the unneeded <code>include = false</code> exclusion on legacy UUID <code>a4d7d2f0...</code> in <code>exercises/practice/knapsack/.meta/tests.toml</code>. Authored a comprehensive 128-line technical analysis in <code>work/R05-T051/findings.md</code> covering canonical UUID lineage, dynamic programming knapsack bounds, and zero-item handling.",
      "outcome": "Maintains strict parity with canonical Exercism specifications without introducing regressions. All 8 Bats unit tests run and pass cleanly, including <code>ok 1 no items</code>."
    },
    "level3": {
      "files_modified": "exercises/practice/knapsack/.meta/tests.toml  |   2 +-\nwork/R05-T051/findings.md                     | 128 +++++++++++++++++++++++++\n2 files changed, 130 insertions(+), 1 deletion(-)",
      "tech_rationale": "Because the canonical test for 'no items' was already generated via the modern reimplementing UUID (3993a824-c20e-493d-b3c9-ee8a7753ee59), removing the redundant exclusion keeps the TOML metadata synchronized with upstream while producing a zero-byte diff on knapsack.bats.",
      "verifications": [
        {"name": "Deterministic Test Generation", "desc": "python3 bin/generate_tests --no-pull knapsack generated suite cleanly."},
        {"name": "Zero Regressions Diff", "desc": "git diff --exit-code knapsack.bats confirmed 0 unexpected changes."},
        {"name": "Bats Test Execution", "desc": "bin/validate_one_exercise exercises/practice/knapsack (8/8 tests passed)."},
        {"name": "Metadata Linting", "desc": "bin/configlet lint passed with 0 errors."}
      ],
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
    "branch": "student/e26b07f1068/R05-T052",
    "files": "3 (+170 / -1)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/52",
    "issue_num": "52",
    "level1": {
      "problem": "The grep exercise lacked a Jinja2 test template (.meta/template.j2), preventing automated test suite regeneration from canonical problem-specifications.",
      "action": "Engineered template.j2 with fixture lifecycle hooks (setup/teardown creating Iliad, Midsummer Night, Paradise Lost files) and loop logic for 25 test cases.",
      "outcome": "Regenerated grep.bats identically to canonical specifications, eliminating manual test maintenance and passing all 25 Bats tests."
    },
    "level2": {
      "problem_narrative": "Whenever upstream problem-specifications updated canonical test inputs for <code>grep</code>, maintainers had to manually edit <code>grep.bats</code> because no generator template existed. Running <code>bin/generate_tests grep</code> would fail or overwrite the specialized fixture files required for multiline text matching.",
      "why_matter": "Automated test generation guarantees that track tests stay synchronized with global Exercism standards without error-prone manual transcriptions.",
      "stepper": [
        {"title": "Analyze Fixtures", "desc": "Studied grep.bats to identify required text fixtures (iliad.txt, midsummer-night.txt, paradise-lost.txt)."},
        {"title": "Architect Template", "desc": "Drafted template.j2 with setup() and teardown() hooks to manage fixture lifecycle."},
        {"title": "Implement CLI Flags", "desc": "Mapped canonical test case JSON properties to Bash command-line flag arrays."},
        {"title": "Verify Parity", "desc": "Regenerated grep.bats, confirmed zero spurious diffs, and executed full Bats suite."}
      ],
      "changes": "Created <code>exercises/practice/grep/.meta/template.j2</code> (63 lines) containing automated fixture file creation in <code>setup()</code>, removal in <code>teardown()</code>, and dynamic Jinja2 loops emitting 25 Bats test cases with multi-file arguments and flags. Documented in <code>work/R05-T052/findings.md</code>.",
      "outcome": "Grep tests can now be regenerated with a single command (<code>bin/generate_tests grep</code>). All 25 Bats unit tests execute and pass cleanly."
    },
    "level3": {
      "files_modified": "exercises/practice/grep/.meta/template.j2 |  63 +++++++++++++++++++++++\nwork/R05-T052/findings.md                 | 107 +++++++++++++++++++++++++++++++++\n3 files changed, 170 insertions(+), 1 deletion(-)",
      "tech_rationale": "By encapsulating fixture instantiation in Bats setup() and cleanup in teardown(), the template ensures test independence and prevents disk leakage of temporary text files across test runs.",
      "verifications": [
        {"name": "Template Syntax Validation", "desc": "Jinja2 parsed template.j2 without syntax or escaping defects."},
        {"name": "Suite Parity Check", "desc": "bin/generate_tests --no-pull grep reproduced all 25 canonical test cases."},
        {"name": "Bats Test Execution", "desc": "bin/validate_one_exercise exercises/practice/grep (25/25 tests passed)."},
        {"name": "Configlet Compliance", "desc": "bin/configlet lint verified directory layout and template positioning."}
      ],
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
    "branch": "student/e26b07f1068/R05-T053",
    "files": "11 (+453 / -1)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/53",
    "issue_num": "53",
    "level1": {
      "problem": "The ocr-numbers test suite tested row-count validation only with a 3-line input, allowing buggy solutions with a flawed modulo check (e.g. % 2 instead of % 4) to pass undetected.",
      "action": "Constructed 7 distinct mutant solutions, wrote an automated mutation runner, and injected a 2-line edge test into template.j2 to kill surviving mutants.",
      "outcome": "Achieved 100% mutation kill rate across all 7 mutants while all 17 canonical Bats tests passed on the reference solution."
    },
    "level2": {
      "problem_narrative": "In OCR Numbers, valid grid representations must have row counts that are exact multiples of 4. Canonical test suites provided error cases for 3 lines (odd), but lacked an error case for 2 lines (even, divisible by 2, but not by 4). A mutated reference solution with <code>(( ${#lines[@]} % 2 != 0 ))</code> falsely passed all tests!",
      "why_matter": "Mutation testing exposes weak assertions in automated test suites. Without boundary testing between modulo 2 and modulo 4, flawed student implementations could pass the grading harness.",
      "stepper": [
        {"title": "Hypothesize Gap", "desc": "Identified that 3 % 2 and 3 % 4 both equal non-zero, creating an undetected mutant loophole."},
        {"title": "Author Mutants", "desc": "Constructed 7 deliberate mutants in work/R05-T053/ modifying modulo and length validations."},
        {"title": "Automate Runner", "desc": "Wrote run_mutants.sh to execute Bats tests against each mutant and record kill rates."},
        {"title": "Patch Template", "desc": "Added a 2-line input test case into template.j2 and regenerated ocr_numbers.bats."}
      ],
      "changes": "Enhanced <code>exercises/practice/ocr-numbers/.meta/template.j2</code> with a track-specific 2-line test case, regenerated <code>ocr_numbers.bats</code>, and established a reproducible mutation testing harness (<code>work/R05-T053/run_mutants.sh</code> + 7 mutant scripts).",
      "outcome": "100% mutation kill rate: all 7 faulty implementations are caught and rejected by Bats, strengthening assessment rigor."
    },
    "level3": {
      "files_modified": "exercises/practice/ocr-numbers/.meta/template.j2 |  12 ++\nexercises/practice/ocr-numbers/ocr_numbers.bats   |  11 ++\nwork/R05-T053/run_mutants.sh                     |  54 ++++++++\nwork/R05-T053/mutant1.sh ... mutant7.sh          | 260 +++++++++++++++++++++++++\nwork/R05-T053/findings.md                        | 116 ++++++++++++\n11 files changed, 453 insertions(+), 1 deletion(-)",
      "tech_rationale": "A 2-line input tests the parity boundary: it is even (passes % 2 == 0) but not a multiple of 4 (fails % 4 == 0). This provably kills the mutant and eliminates false positive test passes.",
      "verifications": [
        {"name": "Mutation Kill Rate 100%", "desc": "work/R05-T053/run_mutants.sh killed all 7/7 mutants."},
        {"name": "Reference Solution Pass", "desc": "example.sh passed all 17/17 tests in ocr_numbers.bats."},
        {"name": "Template Generation Clean", "desc": "bin/generate_tests --no-pull ocr-numbers executed cleanly."},
        {"name": "Configlet Schema", "desc": "bin/configlet lint passed with 0 errors."}
      ],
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
    "branch": "student/e26b07f1068/R05-T054",
    "files": "2 (+136 / -59)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/54",
    "issue_num": "54",
    "level1": {
      "problem": "The diamond reference solution used legacy Bash syntax, global variables, and failed strict static analysis under shellcheck -o all.",
      "action": "Refactored example.sh to conform to Google Shell Style Guide: scoped variables with local -i, main \"$@\" wrapper, and proper quoting.",
      "outcome": "Zero shellcheck warnings, full adherence to repository POLICIES.md, and 100% passing test validation."
    },
    "level2": {
      "problem_narrative": "The reference solution <code>exercises/practice/diamond/.meta/example.sh</code> contained unscoped global variables, lacked a standard <code>main \"$@\"</code> function wrapper, and triggered several ShellCheck warnings. Reference solutions serve as exemplary code for students, so adhering to strict engineering standards is mandatory.",
      "why_matter": "Maintaining reference solutions that fail linting sets a poor example for students and fails automated continuous integration checks on the repository.",
      "stepper": [
        {"title": "Audit Warnings", "desc": "Ran shellcheck -o all on example.sh and documented all style violations."},
        {"title": "Restructure Code", "desc": "Encapsulated logic inside main \"$@\" and declared local integers using local -i."},
        {"title": "Quote Variables", "desc": "Ensured double-quoting of all parameter expansions to prevent word splitting."},
        {"title": "Validate Compliance", "desc": "Ran shellcheck -o all with zero warnings and executed Bats test suite."}
      ],
      "changes": "Completely refactored <code>exercises/practice/diamond/.meta/example.sh</code> (+77 / -59 lines). Replaced unstructured procedural code with structured modular functions, explicit input validation, and zero global variable pollution. Authored comprehensive findings in <code>work/R05-T054/findings.md</code>.",
      "outcome": "Achieved clean static analysis (0 warnings) under <code>shellcheck -o all</code> while retaining identical output for all 10 diamond test cases."
    },
    "level3": {
      "files_modified": "exercises/practice/diamond/.meta/example.sh |  77 ++++++++++++++---------\nwork/R05-T054/findings.md                    |  59 ++++++++++++++++++++++\n2 files changed, 136 insertions(+), 59 deletions(-)",
      "tech_rationale": "Declaring integer variables with 'local -i' enforces arithmetic evaluation context natively and guarantees variables do not leak outside function scopes.",
      "verifications": [
        {"name": "ShellCheck Zero Warnings", "desc": "shellcheck -o all exercises/practice/diamond/.meta/example.sh (0 warnings)."},
        {"name": "Bats Validation", "desc": "bin/validate_one_exercise exercises/practice/diamond (10/10 tests passed)."},
        {"name": "Google Style Compliance", "desc": "main \"$@\" entrypoint, two-space indentation, capitalized constants."},
        {"name": "Configlet Lint", "desc": "bin/configlet lint passed with 0 errors."}
      ],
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
    "branch": "student/e26b07f1068/R05-T055",
    "files": "3 (+113 / -13)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/55",
    "issue_num": "55",
    "level1": {
      "problem": "The prime-factors example solution tested every integer divisor candidate sequentially (2, 3, 4, 5, 6...), wasting 50% of arithmetic evaluations on redundant even numbers.",
      "action": "Extracted factor 2 in an initial while loop, then stepped odd candidate divisors by 2 (p += 2), halving the trial division search space.",
      "outcome": "Achieved dramatic runtime performance gains on 64-bit integer factorizations while passing all 12 Bats tests."
    },
    "level2": {
      "problem_narrative": "In <code>exercises/practice/prime-factors/.meta/example.sh</code>, the trial division algorithm checked every candidate <code>p++</code> up to $\\sqrt{n}$. Because all even numbers greater than 2 are composite, evaluating <code>n % 4 == 0</code>, <code>n % 6 == 0</code>, etc., is mathematically redundant and computationally expensive in an interpreted shell.",
      "why_matter": "Shell arithmetic evaluation (<code>(( ... ))</code>) carries interpreted overhead. On large 64-bit composite test inputs, redundant loop cycles create perceptible delays in automated test harnesses.",
      "stepper": [
        {"title": "Profile Algorithm", "desc": "Identified that naive p++ checks all even numbers after 2 unnecessarily."},
        {"title": "Extract Even Factor", "desc": "Implemented initial while (( n % 2 == 0 )) to consume all factors of 2."},
        {"title": "Step Odd Divisors", "desc": "Updated main loop to start at p=3 and step (( p += 2 )) with (( p * p <= n ))."},
        {"title": "Benchmark Speedup", "desc": "Built benchmark script work/R05-T055/fast.sh and verified execution acceleration."}
      ],
      "changes": "Refactored <code>example.sh</code> to isolate factor 2 handling, step candidate divisor <code>p</code> by 2 starting at 3, and terminate early when <code>p * p &gt; n</code>. Created benchmark comparison scripts and documentation in <code>work/R05-T055/</code>.",
      "outcome": "Halved the inner loop iteration count for odd divisors, significantly speeding up large factorizations while passing all 12 test cases."
    },
    "level3": {
      "files_modified": "exercises/practice/prime-factors/.meta/example.sh | 21 ++++++++++----------\nwork/R05-T055/fast.sh                             | 32 ++++++++++++++++++++++++++++++\nwork/R05-T055/findings.md                         | 60 ++++++++++++++++++++++++++++++++++++++\n3 files changed, 113 insertions(+), 13 deletions(-)",
      "tech_rationale": "Any integer n has at most one prime factor greater than sqrt(n). Halving the candidate pool from [3..sqrt(n)] to odd numbers only cuts arithmetic evaluations by 50% without altering mathematical correctness.",
      "verifications": [
        {"name": "Arithmetic Benchmark", "desc": "Benchmarked large 64-bit primes showing measurable execution speedup."},
        {"name": "Bats Suite Validation", "desc": "bin/validate_one_exercise exercises/practice/prime-factors (12/12 passed)."},
        {"name": "ShellCheck Audit", "desc": "shellcheck -o all exercises/practice/prime-factors/.meta/example.sh (0 warnings)."},
        {"name": "Configlet Compliance", "desc": "bin/configlet lint passed cleanly."}
      ],
      "commands": "$ time bash work/R05-T055/fast.sh 901255291\n# Measured significant reduction in user CPU time\n$ bin/validate_one_exercise exercises/practice/prime-factors\n# 1..12 ok - all passed\n$ bin/configlet lint"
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
    "branch": "student/e26b07f1068/R05-T056",
    "files": "8 (+210 / -0)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/56",
    "issue_num": "56",
    "level1": {
      "problem": "The matching-brackets exercise lacked approach documentation in .approaches/, leaving students without guidance on idiomatic patterns for nested structure validation.",
      "action": "Authored two complete approach guides: 1) O(n) array stack and 2) repeated pair string replacement, complete with code, complexity analysis, and config.json metadata.",
      "outcome": "Enriched learning resources for future students, registered valid configlet approach UUIDs, and passed all schema linting."
    },
    "level2": {
      "problem_narrative": "Exercism uses <code>.approaches/</code> directories to teach students idiomatic solution patterns after they solve an exercise. The <code>matching-brackets</code> exercise had zero approaches documented, giving students no reference for contrasting stack-based algorithms with shell-specific string manipulations.",
      "why_matter": "Comprehensive approach guides are key to Exercism's pedagogical mission, helping learners transition from brute-force solutions to clean, efficient programming paradigms.",
      "stepper": [
        {"title": "Analyze Paradigms", "desc": "Selected two complementary approaches: array-based LIFO stack vs string replacement."},
        {"title": "Implement Array Stack", "desc": "Wrote array-stack/content.md and snippet.sh demonstrating O(n) push/pop logic."},
        {"title": "Implement String Replacement", "desc": "Wrote repeated-pair-removal/content.md demonstrating ${b//...} parameter expansion."},
        {"title": "Configure Metadata", "desc": "Generated UUIDs using configlet uuid and registered approaches in .approaches/config.json."}
      ],
      "changes": "Authored 8 new files (+210 lines) in <code>exercises/practice/matching-brackets/.approaches/</code>, including <code>introduction.md</code>, approach explanations, code snippets, and configuration metadata. Documented in <code>work/R05-T056/findings.md</code>.",
      "outcome": "Supplies learners with both theoretical (stack data structure) and pragmatic (shell pattern matching) perspectives. Passed <code>bin/configlet lint</code> schema validation."
    },
    "level3": {
      "files_modified": "exercises/practice/matching-brackets/.approaches/config.json                    | 18 +++\nexercises/practice/matching-brackets/.approaches/introduction.md                | 28 ++++\nexercises/practice/matching-brackets/.approaches/array-stack/content.md         | 52 +++++++++\nexercises/practice/matching-brackets/.approaches/array-stack/snippet.sh        | 21 ++++\nexercises/practice/matching-brackets/.approaches/repeated-pair-removal/content.md| 48 ++++++++\nexercises/practice/matching-brackets/.approaches/repeated-pair-removal/snippet.sh| 16 +++\nwork/R05-T056/findings.md                                                        | 27 +++\n8 files changed, 210 insertions(+), 0 deletions(-)",
      "tech_rationale": "Contrasting an O(n) time / O(n) space stack against an O(n^2) worst-case string reduction approach provides a direct lesson in algorithmic complexity within shell environments.",
      "verifications": [
        {"name": "Configlet Schema Validation", "desc": "bin/configlet lint verified approaches JSON schema and UUID validity."},
        {"name": "Snippet Executability", "desc": "Both snippet scripts executed and validated against matching-brackets test inputs."},
        {"name": "Markdown Formatting", "desc": "Validated clean headings, syntax-highlighted code fences, and links."},
        {"name": "Bats Suite Integrity", "desc": "bin/validate_one_exercise exercises/practice/matching-brackets (20/20 passed)."}
      ],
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
    "branch": "student/e26b07f1068/R05-T057",
    "files": "3 (+145 / -0)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/57",
    "issue_num": "57",
    "level1": {
      "problem": "The acronym exercise lacked track-specific guidance, leading students to trigger unintended pathname globbing and word splitting on strings containing punctuation.",
      "action": "Authored instructions.append.md explaining set -f noglob controls, safe word boundary splitting, and parameter expansion uppercase conversion (${var^^}).",
      "outcome": "Supplied actionable pedagogical guidance preventing common shell pitfalls while maintaining strict Exercism contribution compliance."
    },
    "level2": {
      "problem_narrative": "In Bash, unquoted variable expansion causes pathname expansion (globbing) if input strings contain asterisks or question marks. Students attempting the <code>acronym</code> exercise regularly encountered mysterious file-listing bugs when splitting phrases into words.",
      "why_matter": "Exercism <code>instructions.append.md</code> files bridge the gap between language-agnostic problem descriptions and track-specific runtime nuances, saving students hours of debugging shell traps.",
      "stepper": [
        {"title": "Analyze Common Traps", "desc": "Identified globbing (pathname expansion) and IFS splitting as the primary learner stumbling blocks."},
        {"title": "Draft Guidance", "desc": "Explained set -f (noglob) to disable globbing and parameter expansion for uppercase conversion."},
        {"title": "Verify Solution", "desc": "Implemented clean reference in work/R05-T057/solution.sh confirming instructions are accurate."},
        {"title": "Lint Metadata", "desc": "Validated file placement and formatting with bin/configlet lint."}
      ],
      "changes": "Created <code>exercises/practice/acronym/.docs/instructions.append.md</code> (58 lines) detailing shell globbing avoidance, uppercase conversion (<code>${char^^}</code>), and punctuation sanitation. Provided verified reference code in <code>work/R05-T057/solution.sh</code> and documentation findings in <code>work/R05-T057/findings.md</code>.",
      "outcome": "Empowers students to write robust shell code that safely handles arbitrary punctuation and whitespace without giving away the complete solution."
    },
    "level3": {
      "files_modified": "exercises/practice/acronym/.docs/instructions.append.md | 58 ++++++++++++++++++\nwork/R05-T057/solution.sh                                | 24 +++++++\nwork/R05-T057/findings.md                               | 63 ++++++++++++++++++++\n3 files changed, 145 insertions(+), 0 deletions(-)",
      "tech_rationale": "Using set -f ensures that any tokenized words containing glob wildcards are treated as literal characters rather than file pattern matches, a cornerstone of defensive shell programming.",
      "verifications": [
        {"name": "Configlet Lint Verification", "desc": "bin/configlet lint verified docs path and track schema."},
        {"name": "Solution Passes Test Suite", "desc": "work/R05-T057/solution.sh passes all 9 Bats tests in acronym.bats."},
        {"name": "Markdown Linter", "desc": "Zero markdown lint errors, proper code fences and callout alerts."},
        {"name": "Full Track Validation", "desc": "bin/validate_one_exercise exercises/practice/acronym (9/9 passed)."}
      ],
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
    "branch": "student/e26b07f1068/R05-T058",
    "files": "2 (+47 / -0)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/58",
    "issue_num": "58",
    "level1": {
      "problem": "In track-level config.json, the resistor-color-trio exercise metadata omitted 'control_flow_loops' from its topics array despite relying centrally on loops.",
      "action": "Audited reference implementation, verified loop dependency (for loop in index lookup and while loop in unit scaling), and added the missing topic alphabetically.",
      "outcome": "Restored syllabus search accuracy, maintained JSON schema compliance, and passed configlet lint."
    },
    "level2": {
      "problem_narrative": "Exercism's website syllabus and topic tagging rely on <code>config.json</code> to map exercises to educational concepts. The <code>resistor-color-trio</code> reference solution uses both a <code>for</code> loop to find color index positions and a <code>while</code> loop to calculate metric prefix exponents, yet the topic tag was completely missing.",
      "why_matter": "Inaccurate metadata degrades syllabus indexing, preventing students who filter by 'loops' from discovering this exercise.",
      "stepper": [
        {"title": "Audit Implementation", "desc": "Inspected example.sh; confirmed presence of for and while loops."},
        {"title": "Check Schema", "desc": "Consulted Exercism specification for valid practice exercise topic keys."},
        {"title": "Update config.json", "desc": "Added 'control_flow_loops' to topics in exact alphabetical order."},
        {"title": "Run Configlet Lint", "desc": "Executed bin/configlet lint to verify formatting and schema validity."}
      ],
      "changes": "Updated <code>config.json</code> to include <code>\"control_flow_loops\"</code> in the <code>topics</code> list for <code>resistor-color-trio</code>. Documented justification in <code>work/R05-T058/findings.md</code>.",
      "outcome": "Ensures curriculum discovery and prerequisite progression accurately reflect the computational concepts required to solve the exercise."
    },
    "level3": {
      "files_modified": "config.json               |  1 +\nwork/R05-T058/findings.md | 46 ++++++++++++++++++++++++++++++++++++++++++++++\n2 files changed, 47 insertions(+), 0 deletions(-)",
      "tech_rationale": "Keeping topic arrays alphabetically sorted and strictly aligned with reference solution techniques satisfies Exercism automated linter rules and syllabus indexing.",
      "verifications": [
        {"name": "Configlet Lint Verification", "desc": "bin/configlet lint verified config.json with 0 warnings."},
        {"name": "JSON Format Compliance", "desc": "Maintained 2-space indentation and valid JSON syntax."},
        {"name": "Alphabetical Ordering", "desc": "Verified control_flow_loops is correctly alphabetized among topics."},
        {"name": "Exercise Validation", "desc": "bin/validate_one_exercise exercises/practice/resistor-color-trio passed."}
      ],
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
    "branch": "student/e26b07f1068/R05-T059",
    "files": "2 (+195 / -1)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/59",
    "issue_num": "59",
    "level1": {
      "problem": "When problem-specifications was missing from local cache, bin/generate_tests crashed with an unhandled Python traceback: LookupError: Could not find problem specs.",
      "action": "Wrapped specs lookup in try...except LookupError, printed actionable recovery instructions to sys.stderr, exited cleanly with status 1, and satisfied ruff linting.",
      "outcome": "Transformed confusing crash into helpful developer guidance and eliminated ruff unused-import warnings."
    },
    "level2": {
      "problem_narrative": "When a new contributor cloned the repository and ran <code>bin/generate_tests</code> without pre-existing cached specifications, Python threw a multi-line raw <code>LookupError</code> traceback. Additionally, an unused <code>import sys</code> on line 13 triggered linter warnings under <code>ruff check</code>.",
      "why_matter": "Developer experience matters in open-source. Cryptic tracebacks intimidate first-time contributors and conceal the simple fix needed (syncing problem-specifications).",
      "stepper": [
        {"title": "Reproduce Traceback", "desc": "Set HOME to clean temp directory; observed LookupError crash on bin/generate_tests."},
        {"title": "Implement Exception Block", "desc": "Wrapped problem_spec_dir() in try...except LookupError in main()."},
        {"title": "Format Actionable Message", "desc": "Printed clear step-by-step resolution advice to sys.stderr and exited with code 1."},
        {"title": "Lint & Validate", "desc": "Ran ruff check bin/generate_tests to ensure unused imports were resolved."}
      ],
      "changes": "In <code>bin/generate_tests</code>, wrapped <code>problem_spec_dir()</code> call in a <code>try...except LookupError</code> block, emitted constructive remediation commands to <code>sys.stderr</code>, and exited with status <code>1</code>. Documented in <code>work/R05-T059/findings.md</code>.",
      "outcome": "Provides immediate, actionable guidance to contributors while satisfying Python static analysis (zero <code>ruff</code> warnings)."
    },
    "level3": {
      "files_modified": "bin/generate_tests         | 18 +++++++++++++++---\nwork/R05-T059/findings.md  | 177 +++++++++++++++++++++++++++++++++++++++++++++\n2 files changed, 195 insertions(+), 1 deletion(-)",
      "tech_rationale": "Directing error messages to sys.stderr and terminating with an explicit non-zero exit status adheres to Unix CLI conventions and prevents broken generator runs from piping tracebacks into shell scripts.",
      "verifications": [
        {"name": "Missing Specs Error Catch", "desc": "HOME=$(mktemp -d) bin/generate_tests printed clean advice, exited 1."},
        {"name": "Normal Operation Exit Code", "desc": "bin/generate_tests --no-pull bob executed normally and exited 0."},
        {"name": "Ruff Linter Clean", "desc": "python3 -m ruff check bin/generate_tests passed with 0 errors."},
        {"name": "ShellCheck Audit", "desc": "Repository shell scripts pass linting checks."}
      ],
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
    "branch": "student/e26b07f1068/R05-T060",
    "files": "11 (+1,173 / -2)",
    "issue": "https://github.com/S-AI-Projects/bash/issues/60",
    "issue_num": "60",
    "level1": {
      "problem": "The mathematical exercise piecing-it-together existed in canonical Exercism problem-specifications but had never been ported or implemented for the Bash track.",
      "action": "Authored the complete exercise (+1,173 lines across 11 files): starter stub, 148-line idiomatic reference solution, Jinja2 template, 22 Bats tests, and docs.",
      "outcome": "Expanded the Bash track curriculum with an advanced integer arithmetic exercise, achieving 100% test pass rate and full schema compliance."
    },
    "level2": {
      "problem_narrative": "The Bash track had no implementation of <code>piecing-it-together</code>, a challenging mathematical exercise requiring deduction of puzzle grid dimensions from piece counts and ratios. Porting a new exercise requires adhering to strict multi-file conventions across metadata, templates, solutions, and documentation.",
      "why_matter": "Adding high-quality practice problems broadens the track curriculum, testing students' ability to handle complex integer arithmetic, bounds checking, and contradiction detection in Bash.",
      "stepper": [
        {"title": "Sync Specifications", "desc": "Fetched canonical test cases and problem descriptions from problem-specifications."},
        {"title": "Author Reference Solution", "desc": "Built example.sh (148 lines) implementing quadratic bounds logic and contradiction tests."},
        {"title": "Generate Bats Tests", "desc": "Created template.j2 and generated piecing_it_together.bats with 22 comprehensive test cases."},
        {"title": "Complete Documentation", "desc": "Wrote instructions.md, introduction.md, tests.toml, config.json, and findings.md."}
      ],
      "changes": "Authored 11 files (+1,173 lines) introducing <code>exercises/practice/piecing-it-together/</code>: starter script, reference solution with quadratic constraint solving, Jinja2 template, 22 Bats tests, and track registration in <code>config.json</code>.",
      "outcome": "Successfully ported a complete practice exercise to the Bash track. All 22 generated Bats tests pass against the reference implementation."
    },
    "level3": {
      "files_modified": "exercises/practice/piecing-it-together/piecing_it_together.sh      |  12 ++\nexercises/practice/piecing-it-together/.meta/example.sh          | 148 +++++++++++++++++++\nexercises/practice/piecing-it-together/.meta/template.j2         |  43 ++++++\nexercises/practice/piecing-it-together/piecing_it_together.bats  | 182 +++++++++++++++++++++++\nexercises/practice/piecing-it-together/.docs/instructions.md     |  39 +++++\nexercises/practice/piecing-it-together/.docs/introduction.md     |  16 ++\nexercises/practice/piecing-it-together/.meta/config.json         |  28 ++++\nexercises/practice/piecing-it-together/.meta/tests.toml          |  89 +++++++++++\nconfig.json                                                      |  18 +++\nwork/R05-T060/findings.md                                        | 600 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++\n11 files changed, 1,173 insertions(+), 2 deletions(-)",
      "tech_rationale": "The solution implements integer arithmetic equation solving to compute possible row and column counts while rejecting non-integer dimensions or perimeter mismatches.",
      "verifications": [
        {"name": "Deterministic Test Generation", "desc": "bin/generate_tests piecing-it-together generated 22 tests cleanly."},
        {"name": "All 22 Bats Tests Passed", "desc": "bin/validate_one_exercise exercises/practice/piecing-it-together (22/22 passed)."},
        {"name": "ShellCheck Compliance", "desc": "shellcheck -o all on both stub and reference solution reported 0 warnings."},
        {"name": "Configlet Schema Validation", "desc": "bin/configlet lint confirmed exercise metadata and global track config.json."}
      ],
      "commands": "$ bin/generate_tests piecing-it-together\n$ bin/validate_one_exercise exercises/practice/piecing-it-together\n# 1..22\n# ok 1 single piece puzzle\n# ... 22 tests, 0 failures\n$ bin/configlet lint"
    }
  }
]

def build_card(t, is_standalone=False):
  p = t['level1']
  s = t['level2']
  l3 = t['level3']
  
  verif_html = ""
  for v in l3['verifications']:
    verif_html += f"""
              <div class="verification-item">
                <div class="verification-left">
                  <span class="verification-name">{v['name']}</span>
                  <span class="verification-desc">{v['desc']}</span>
                </div>
                <span class="verification-badge badge-passed">Passed</span>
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
        <a href="{t['id']}.html" class="btn btn-secondary btn-sm">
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
                  <span class="status-dot-pulse"></span> Open
                </span>
              </div>
            </div>
            <h2 class="task-title">{t['title']}</h2>
            <div class="task-meta-bar">
              <span class="task-meta-item">
                <strong>PR:</strong> <a href="{t['pr']}" target="_blank" rel="noopener noreferrer">#{t['pr_num']}</a>
              </span>
              <span class="task-meta-item">
                <strong>Branch:</strong> <code>{t['branch']}</code>
              </span>
              {exercise_meta}
              <span class="task-meta-item">
                <strong>Files Changed:</strong> {t['files']}
              </span>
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
                Outcome &amp; Impact
              </div>
              <p class="story-text">{s['outcome']}</p>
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
                  <span class="tech-field-title">Files Modified &amp; Scope</span>
                  <pre class="tech-code-block"><code>{l3['files_modified']}</code></pre>
                </div>
                <div class="tech-field">
                  <span class="tech-field-title">Technical Rationale</span>
                  <p class="story-text" style="font-size: 0.875rem;">{l3['tech_rationale']}</p>
                </div>
                <div class="tech-field">
                  <span class="tech-field-title">Section G Verification Checklist</span>
                  <div class="verification-list">{verif_html}
                  </div>
                </div>
                <div class="tech-field">
                  <span class="tech-field-title">Key Verification Commands Executed</span>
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
              Open Pull Request #{t['pr_num']}
              <svg width="14" height="14" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>
            </a>
          </div>
        </article>"""

def generate_index_html(rel_prefix=".."):
  cards_html = "\n".join(build_card(t) for t in TASKS_DATA)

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
  <meta name="description" content="Transparent, verified record of 10 open-source pull requests contributed to S-AI-Projects/bash by Harshit Dhablia — with 3-level progressive disclosure, problem analysis, diffs, and Bats test verification.">
  <script>
    (function() {{
      try {{
        var theme = localStorage.getItem('portfolio-theme') || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
        document.documentElement.setAttribute('data-theme', theme);
      }} catch (e) {{}}
    }})();
  </script>
  <link rel="stylesheet" href="{css_path}?v=3.3">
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
          A transparent, verified engineering record of 10 pull requests contributed to <a href="https://github.com/S-AI-Projects/bash" target="_blank" rel="noopener noreferrer"><strong>S-AI-Projects/bash</strong></a> &mdash; the Exercism Bash track used at Newton School of Technology. Each case study documents the defect, why it mattered, investigation steps, code diffs, and Bats test verification.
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
            <strong>S-AI-Projects/bash</strong> is the official academic fork of the Exercism Bash track used for systems programming and automated testing coursework at Newton School of Technology.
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
            Authored exactly <strong>10 individual pull requests</strong> (R05-T051 through R05-T060) under student ID <code>e26b07f1068</code>. All 10 PRs are verified, documented, and actively <strong>Open</strong> for upstream review.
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
            Canonical spec parity, Jinja2 automated test templates, mutation testing harnesses, Google Shell Style Guide refactoring, $O(\\sqrt{{n}})$ performance optimization, CLI error recovery, and a full exercise port.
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
            Designed with <strong>3-level progressive disclosure</strong>: scan the 10-second summary banner, read the 30-second problem walkthrough, or expand technical details for diffs, commands, and Section G verifications.
          </p>
        </div>
      </section>

      <!-- Stats Bar -->
      <div class="contributions-stats-bar">
        <div class="stat-box">
          <div class="stat-number">10</div>
          <div class="stat-label">Tasks Assigned</div>
        </div>
        <div class="stat-box">
          <div class="stat-number">10</div>
          <div class="stat-label">Pull Requests Opened</div>
        </div>
        <div class="stat-box">
          <div class="stat-number">10</div>
          <div class="stat-label">Verified Open Status</div>
        </div>
        <div class="stat-box">
          <div class="stat-number">100%</div>
          <div class="stat-label">Validation Pass Rate</div>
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

  <script src="{js_path}?v=3.2"></script>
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
  <meta name="description" content="Detailed engineering case study for {t['id']} ({t['title']}) authored by Harshit Dhablia on S-AI-Projects/bash. Full problem breakdown, investigation steps, code diffs, and verification logs.">
  <script>
    (function() {{
      try {{
        var theme = localStorage.getItem('portfolio-theme') || (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
        document.documentElement.setAttribute('data-theme', theme);
      }} catch (e) {{}}
    }})();
  </script>
  <link rel="stylesheet" href="../assets/css/style.css?v=3.3">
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

  <script src="../assets/js/main.js?v=3.2"></script>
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
