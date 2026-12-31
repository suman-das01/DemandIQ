import json
import unittest
from app import app, sample
from engine import analyze


class Tests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home(self):
        self.assertIn(b"DemandIQ", self.client.get("/").data)

    def test_example(self):
        response = self.client.post("/api/analyze", json=sample)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json["rows"])

    def test_missing_fields(self):
        self.assertEqual(self.client.post("/api/analyze", json={}).status_code, 400)

    def test_browser_payload(self):
        response = self.client.post(
            "/api/analyze", data={"payload": json.dumps(sample)}
        )
        self.assertEqual(response.json, analyze(sample))

    def test_flat(self):
        store = dict(sample["stores"][0], weekly=[10] * 12, on_hand=5)
        result = analyze({"stores": [store], "uplift_pct": 20})
        self.assertEqual(result["metrics"]["Order units"], 7)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            analyze(dict(sample, stores=sample["stores"] * 2))

    def test_total(self):
        result = analyze(sample)
        self.assertEqual(
            result["metrics"]["Next week"], sum(r[3] for r in result["rows"])
        )
