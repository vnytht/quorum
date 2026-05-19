from __future__ import annotations

import argparse
import json
from pathlib import Path

from backend.quorum.evaluation import run_retrieval_eval


ROOT = Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate Quorum retrieval quality.")
    parser.add_argument("--top-k", type=int, default=8)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    report = run_retrieval_eval(
        corpus_dir=ROOT / "data" / "quorum_demo_corpus",
        eval_path=ROOT / "eval" / "quorum_eval_set.json",
        top_k=args.top_k,
    )

    print(f"Cases: {report['case_count']}")
    print(f"Recall@{report['top_k']}: {report['recall_at_k']}")
    print(f"MRR: {report['mrr']}")
    print(f"Hit rate: {report['hit_rate']}")

    print("\nCase details:")
    for item in report["results"]:
        status = "hit" if item["hit"] else "miss"
        print(f"- {item['id']} {status} recall={item['recall_at_k']} rr={item['reciprocal_rank']}")

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"\nSaved report to {args.output}")


if __name__ == "__main__":
    main()
