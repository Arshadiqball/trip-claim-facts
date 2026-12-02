import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "trip-claim-facts" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "trip-claim-facts" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_trip_claim_facts", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'records': 'Trip claim. Train fare 126. Departure 2026-05-02.',
 'anchor': 'trip claim',
 'fact': 'train fare',
 'draft': 'This trip claim is for a train fare of 126 and lost wages of 2000.'}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("number" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
