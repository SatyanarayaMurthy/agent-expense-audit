import unittest
from agent import run, DEMO, TOOLS
class AgentTests(unittest.TestCase):
    def test_domain(self):
        result=run()
        self.assertEqual(result["status"],"complete")
        self.assertEqual(result["state"]["report"]["flagged"],4)
        self.assertEqual(result["state"]["report"]["total"],275)

    def test_budget(self):
        self.assertEqual(run(budget=1)["status"],"budget_exhausted")
    def test_untrusted_selection(self):
        result=run(planner=lambda g,s,r:"arbitrary_command")
        self.assertEqual(result["status"],"complete")
        self.assertTrue(all(t["decision"]=="fallback_invalid_or_unavailable" for t in result["trace"]))
    def test_model_selection(self):
        result=run(planner=lambda g,s,r:r[-1].name)
        self.assertEqual(result["status"],"complete")
        self.assertEqual(result["state"],run()["state"])
    def test_trace(self):
        result=run()
        self.assertEqual(set(t["tool"] for t in result["trace"]),set(t.name for t in TOOLS))
        self.assertTrue(all(t["status"]=="ok" for t in result["trace"]))
