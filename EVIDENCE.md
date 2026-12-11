# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: f0c2d7acaf41d14ecc51fac25ffe69157cd33fe7
- Reused lab files, tests and examples: calculator.py test_calculator.py ci.yml
- Feature branch and PR: coursework, feature branch = coursework_tests, pull request link = https://github.com/XanderJohnson7911/calculator/pull/7  pull request is saved as an image : pull_request.png
- Self-review: In pull request description, the why on tests could have been more clear. Example test could have been provided in the description to give an idea of what a test added was

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1   Test = ("subtract", "10", "5"), 10-5
- Expected result and actual failure: Expected result = OK5 ("OK", 5.0, "") Actual Failure = NotImplementedError
- Before/fix commits: Before = 393b5c619c7165fa154ad96554b980544073de43     After = a0f9112e9d141459db383ba80653f98246c7d946
- Failing/passing local runs: Failing = (Command = python3 -m pytest -v   Outcome = 1 failure, 6 passes, NotImplementedError       Log saved in local-before.txt) After Passing (Command = python3 -m pytest -v    Outcome = 7 passes (All passed)     Log saved in local-after.txt)
- Failing/passing CI runs: Both CI runs saved in evidence/ , failing = ci-before.png, passing = ci.after.png
- CI diagnosis: Event = push  Runner = yaml version 2.338.2   Job = tests    Failed step = run the tests     Useful Log Message = FAILED test_batch_calculator.py::test_subtract - NotImplementedError: Complete process_calculation for the coursework
- Cause and implementation fix: Failure caused due to process_calculation in batch_calcultor.py not being implemented. Fixed by implementing functionality into batch_calcuation.py so that it can pass the test

- R4 -> Summary and one error explained
- Summary - 4 calculations passed, 4 calculations failed. The 4 calculations failed due to errors in given calculations, like invalid operators. Correct error outputs were produced after an error occured and batch_calculator.py continued to run after these errors, showing they did not break the program
- One error explained - One error was due to an attempt to divide 9 by 0, which is impossible. A DIVISION_BY_ZERO error was produced 

## 3. Repeatable checks and local hook

- Common check script: The check script is stored in scripts/check.sh  Run using ./scripts/check.sh in the main calculator directory. Same command used in CI
- Prerequisites and hook installation: Reference README.md for hook installation instructions
- Blocked commit attempt: Changed test_subtract in test_batch_calculator to ("subtract", "5", "5") == ("OK", 5.0, ""), meaning 5-5=5. This will cause the test to fail and the commit to be rejected. Base Commit = 14c1aa89962992a54dfe2a2bedcb450a7bb80204
- Permitted commit after the fix: Fixed test_subtract to produce the correct output, all tests now pass. Commit = bf6079b400b02d49567efcbc31abb7891c8b20c8
- Hook limitations and independent CI checks: The hook can prevent errors from being committed and causing further damage. The limitation to this is that it won't be able to predict any errors that occur when pushing the commit to github. If the branch on github is a few commits ahead of the pushed commit, errors could occur when changes conflict. This is why we still need the ci.yml workflow to catch these errors

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: Summary - 4 calculations passed, 4 calculations failed. The 4 calculations failed due to errors in given calculations, like invalid operators.  One error explained - One error was due to an attempt to divide 9 by 0, which is impossible. A DIVISION_BY_ZERO error was produced [summary, one error and later successful records]
- Python version and Docker environment: Python Version 3.12.3 . Docker Environment - podman version 4.9.3    Operating System = Linux

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
