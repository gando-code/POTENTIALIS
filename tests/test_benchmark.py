import unittest
from src.benchmark import trial, run
class RecoveryTests(unittest.TestCase):
    def test_common_failure(self):
        self.assertEqual(trial(1,common=1),0)
    def test_no_failure(self):
        self.assertEqual(trial(1,failure=0,common=0),1)
    def test_monotonic(self):
        x=run(1000)
        self.assertEqual(list(x.values()),sorted(x.values()))
