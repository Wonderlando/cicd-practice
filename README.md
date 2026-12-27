# CI/CD practice repo

A tiny SQL agent project with the CI/CD parts left blank for you to fill in.
The "agent" is a fake one with canned answers, so there is no API key and no cost.

Search for `TODO` to find every blank. Try each step before you open `solutions/`.

## What's here

| File | Status |
| --- | --- |
| `agent/db.py` | Written, but contains **one planted bug** |
| `agent/fake_agent.py` | Done. Stands in for the real LLM |
| `data/seed.py` | Done. Builds the sample database |
| `app.py` | Done. A small web page to deploy |
| `tests/test_db.py` | One example test, five for you to write |
| `.github/workflows/ci.yml` | Mostly blank |
| `evals/run_evals.py` | Missing its pass/fail check |

## Step 0: Set up

You need Python 3.11 or newer. From this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest
```

You should see `1 passed, 5 skipped`. Each skip is a test you will write.

Then create an empty GitHub repo and push this folder to it:

```bash
git init -b main
git add .
git commit -m "Start CI/CD practice"
git remote add origin <your repo URL>
git push -u origin main
```

Make the repo **public** if you use GitHub's free plan, because step 4 needs
branch protection, which free private repos don't have. There are no secrets here.

## Step 1: Write the tests

Fill in the five TODOs in `tests/test_db.py`. Run `pytest` after each one.
The sample data is listed at the top of `data/seed.py`, so work out the expected
answers from that by hand, not by copying whatever the code returns.

**Done when:** no tests are skipped, and exactly one fails.

## Step 2: Fix the bug

That failure is the planted bug. Read the message, then fix `agent/db.py`,
not the test.

**Done when:** `pytest` shows `6 passed`.

## Step 3: Run the tests on GitHub

Do this on a branch:

```bash
git switch -c add-ci
```

Fill in the TODOs in `.github/workflows/ci.yml`, commit, push the branch and open
a pull request. Look at the Checks section at the bottom of the pull request.

**Done when:** the `test` check is green. Merge it.

## Step 4: Break it on purpose

1. In your repo settings, add a branch rule for `main` that requires a pull
   request and requires the `test` check to pass.
2. On a new branch, change the 90 in `data/seed.py` to 9.
3. Open a pull request. Find the failing test in the logs.
4. Try to merge it. GitHub should stop you.
5. Change it back to 90, push again, and watch the check turn green.

**Done when:** you have seen a red check block a merge.

## Step 5: Add an eval gate

An LLM's answers vary, so you test it with a score instead of requiring every
answer to be right.

1. Run `python data/seed.py`, then `python evals/run_evals.py`. The score is 0.75.
2. Fill in the TODO in `evals/run_evals.py` so `--min-score` works.
3. Check it: `--min-score 0.7` should pass and `--min-score 0.9` should fail.
   Run `echo $?` straight after each one to see the exit code (0 is a pass).
   In PowerShell, use `echo $LASTEXITCODE`.
4. Create `.github/workflows/evals.yml`. Run it only on pull requests that change
   `agent/`, `data/` or `evals/`.

**Done when:** the evals run on a pull request that changes `agent/`, and don't
run on one that only changes this README.

Editing README

## Step 6: Deploy it

1. Create a Railway service from your GitHub repo.
2. Set the start command to `python app.py`, and generate a public domain.
3. Turn on **Wait for CI** in the service settings. It needs a workflow that runs
   on pushes to `main`, which is why `ci.yml` has that trigger.
4. Merge a small change to `app.py` and watch: tests first, then the deploy.

**Done when:** a merged change shows up on your live page without you deploying it.

## Explain it out loud

- What starts your workflow, and where does it run?
- How does GitHub know that a step failed?
- Why are the evals separate from the tests?
- Why not require the evals check before merging, given its path filter?
- What would you do if a bad change reached production anyway?

Suggested answers are in `solutions/NOTES.md`.
