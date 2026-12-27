"""Score the agent on a set of questions. Run with: python evals/run_evals.py"""

import argparse
import json
from pathlib import Path

from agent.fake_agent import ask

QUESTIONS = Path(__file__).parent / "questions.json"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-score", type=float, default=0.0)
    args = parser.parse_args()

    cases = json.loads(QUESTIONS.read_text(encoding="utf-8"))
    passed = 0
    for case in cases:
        answer = ask(case["question"])
        ok = answer == case["expected"]
        passed += ok
        print(f"{'PASS' if ok else 'FAIL'}  {case['question']}  got {answer}")

    score = passed / len(cases)
    print(f"\nScore: {score:.2f} (minimum {args.min_score:.2f})")

    if score < args.min_score:
        return 1
    # TODO: return 1 if the score is below args.min_score.
    # The return value becomes the exit code: 0 means success and anything else
    # means failure. That is how GitHub Actions knows whether a step passed.
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
