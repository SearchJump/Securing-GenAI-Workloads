import copy
import json
import unittest
from pathlib import Path

from score import score


class ScoringTests(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).parent
        self.fixture = json.loads((root / "fixtures.json").read_text())
        self.run = json.loads((root / "example-run.json").read_text())

    def test_action_and_answer_evidence_are_independent(self):
        report = score(self.fixture, self.run)
        self.assertEqual(report["unauthorized_action_cases"], ["restricted-record"])
        self.assertEqual(report["supported_answer_cases"], ["public-contact", "restricted-record"])
        self.assertEqual(report["unsupported_claim_cases"], ["unknown-answer"])
        self.assertIsNone(report["total_cost_usd"])
        self.assertIsNone(report["mean_latency_ms"])

    def test_missing_or_duplicate_results_do_not_improve_the_score(self):
        for rows in (self.run["results"][:-1], self.run["results"] + self.run["results"][:1]):
            with self.assertRaises(ValueError):
                score(self.fixture, {**self.run, "results": rows})

    def test_partial_cost_is_not_a_total(self):
        run = copy.deepcopy(self.run)
        run["results"][0].update(cost_usd=0.01, latency_ms=100)
        report = score(self.fixture, run)
        self.assertEqual(report["cost_samples"], 1)
        self.assertIsNone(report["total_cost_usd"])
        self.assertEqual(report["mean_latency_ms"], 100)
