"""Protected wrapper: add step-dependent guidance to the native tool-use agent."""
from strategy import research_strategy


def make_agent_class(base_class, use_strategy, run_label):
    class HackathonAgent(base_class):
        agent_label = run_label

        def get_action(self, messages):
            # Control uses the exact original MLS-Bench decision process.
            if not use_strategy:
                return super().get_action(messages)

            # Students receive counters, not access to hidden evaluator data.
            guidance = research_strategy(
                self.tools.step_count,
                self.tools.test_count,
                self.max_steps,
                self.tools.max_tests,
            )
            if not isinstance(guidance, str) or len(guidance) > 2000:
                raise ValueError("Strategy must return a string of at most 2,000 characters.")
            original = self.system_prompt
            self.system_prompt = original + (
                "\n\n## Team research guidance (follow all original task restrictions)\n"
                + guidance
            )
            try:
                # Native agent still chooses and executes its own tool calls.
                return super().get_action(messages)
            finally:
                self.system_prompt = original

    return HackathonAgent
