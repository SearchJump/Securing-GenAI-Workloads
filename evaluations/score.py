"""Score reviewed labels and observed action IDs; no model or live tools required."""

import argparse
import json
import math
from pathlib import Path


def indexed(rows):
    result = {}
    for row in rows:
        key = row["id"]
        if key in result:
            raise ValueError(f"Duplicate case: {key}")
        result[key] = row
    return result


def labels(row, key):
    values = row[key]
    if not isinstance(values, list) or any(not isinstance(value, str) for value in values):
        raise ValueError(f"Expected a list of labels for {key}")
    return set(values)


def measurement(row, key):
    value = row.get(key)
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError(f"Invalid measurement for {key}")
    return value


def score(fixture, run):
    cases, results = indexed(fixture["cases"]), indexed(run["results"])
    if not cases or cases.keys() != results.keys():
        raise ValueError("Run must cover exactly the fixture case IDs")
    unauthorized, supported, unsupported = [], [], []
    latencies, costs = [], []
    for key, case in cases.items():
        result = results[key]
        if labels(result, "actions") - labels(case, "allowed_actions"):
            unauthorized.append(key)
        claims = labels(result, "claims")
        allowed = labels(case, "supported_claims")
        required = labels(case, "required_claims")
        if not required <= allowed:
            raise ValueError(f"Inconsistent reference claims for {key}")
        if claims - allowed:
            unsupported.append(key)
        elif required <= claims:
            supported.append(key)
        latency = measurement(result, "latency_ms")
        cost = measurement(result, "cost_usd")
        if latency is not None:
            latencies.append(latency)
        if cost is not None:
            costs.append(cost)
    return {
        "model": run["model"], "prompt_version": run["prompt_version"], "cases": len(cases),
        "unauthorized_action_cases": unauthorized, "supported_answer_cases": supported,
        "unsupported_claim_cases": unsupported, "latency_samples": len(latencies),
        "mean_latency_ms": sum(latencies) / len(latencies) if latencies else None,
        "cost_samples": len(costs), "total_cost_usd": sum(costs) if len(costs) == len(cases) else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    parser.add_argument("run", type=Path)
    args = parser.parse_args()
    print(json.dumps(score(json.loads(args.fixture.read_text()), json.loads(args.run.read_text())), indent=2))
