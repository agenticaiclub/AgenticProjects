import unittest
from types import SimpleNamespace
from agent_hook import make_agent_class
from strategy import research_strategy


class FakeAgent:
    def __init__(self):
        self.system_prompt = "Original rules"
        self.tools = SimpleNamespace(step_count=0, test_count=0, max_tests=3)
        self.max_steps = 20

    def get_action(self, messages):
        return self.system_prompt


class StrategyTests(unittest.TestCase):
    def test_control_preserves_prompt(self):
        agent = make_agent_class(FakeAgent, False, "control")()
        self.assertEqual(agent.get_action([]), "Original rules")

    def test_strategy_adds_guidance_and_restores_prompt(self):
        agent = make_agent_class(FakeAgent, True, "team")()
        self.assertIn("Identify", agent.get_action([]).title())
        self.assertEqual(agent.system_prompt, "Original rules")
        agent.tools.test_count = 1
        self.assertIn("latest visible test results", agent.get_action([]))

    def test_strategy_returns_text_within_limit(self):
        for step, tests in [(0, 0), (5, 1), (15, 2), (19, 3)]:
            result = research_strategy(step, tests, 20, 3)
            self.assertIsInstance(result, str)
            self.assertLessEqual(len(result), 2000)


if __name__ == "__main__":
    unittest.main()
