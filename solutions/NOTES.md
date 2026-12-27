# Solutions

## Step 1: tests

See `test_db.py` in this folder.

## Step 2: the bug

`run_query` in `agent/db.py` returned one row too many. The last line should be:

```python
return conn.execute(sql).fetchmany(max_rows)
```

## Step 3: workflow

See `ci.yml` in this folder.

## Step 5: eval gate

In `evals/run_evals.py`, replace `return 0` with:

```python
return 1 if score < args.min_score else 0
```

The workflow is `evals.yml` in this folder.

## Explain it out loud

**What starts your workflow, and where does it run?**
Opening or updating a pull request, or pushing to `main`. It runs on a fresh
temporary Linux machine from GitHub, which is why each run reinstalls everything.

**How does GitHub know that a step failed?**
By the command's exit code. Zero is success and anything else is failure, which
stops the job.

**Why are the evals separate from the tests?**
Tests are fast, free and give the same result every time. Real evals cost money
and vary between runs, so they run less often and use a minimum score.

**Why not require the evals check before merging, given its path filter?**
On a pull request that touches none of those paths, the workflow never runs. A
required check that never reports stays pending and blocks the merge.

**What would you do if a bad change reached production anyway?**
Restore service first by redeploying the last good version or reverting the
commit. Then find the cause, and add a test that would have caught it.
