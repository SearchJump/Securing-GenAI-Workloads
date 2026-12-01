"""Exercise the real Qdrant filter with equally ranked synthetic documents."""

import json
import unittest
from pathlib import Path

import numpy as np
from qdrant_client import QdrantClient

from database import SecureVectorDB


class FixedEmbedding:
    def encode(self, text):
        return np.array([1.0] + [0.0] * 383)


class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.client = QdrantClient(":memory:")
        self.addCleanup(self.client.close)
        self.db = SecureVectorDB(self.client, FixedEmbedding())
        self.db.initialize_collection()
        fixture = Path(__file__).parent / "fixtures" / "retrieval.json"
        self.documents = json.loads(fixture.read_text(encoding="utf-8"))
        self.db.ingest_documents(self.documents)

    def test_actual_query_returns_only_permitted_ids(self):
        for clearance, allowed in (("employee", {11}), ("unknown", {11}), ("admin", {11, 12})):
            with self.subTest(clearance=clearance):
                hits = self.db.search_points("onboarding contacts", clearance)
                self.assertEqual({hit.id for hit in hits}, allowed)
                expected_text = {doc["text"] for doc in self.documents if doc["id"] in allowed}
                self.assertEqual(set(self.db.secure_search("onboarding contacts", clearance)), expected_text)
