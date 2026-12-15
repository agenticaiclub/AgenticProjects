"""STUDENT FILE: design the research strategy, not the bandit solution."""


def research_strategy(step, tests, max_steps, max_tests):
    """Return guidance for the next agent decision. No extra model calls.

    step: number of actions already taken
    tests: number of experiments already attempted
    max_steps / max_tests: fixed budgets for everyone
    The agent also receives its original conversation and tool results.
    """
    if tests == 0:
        return (
            "Inspect the baseline policies and identify one algorithmic weakness. "
            "Compare two plausible hypotheses, choose one, and edit the permitted "
            "BanditPolicy region. Test the change promptly."
        )

    if tests < max_tests and max_steps - step > 2:
        return (
            "Review the latest visible test results. Explain which hypothesis "
            "they support or contradict in your next decision. Make one motivated "
            "algorithmic change, then test it. Avoid repeating a failed change. "
            "Do not optimize for hidden evaluation settings."
        )

    return (
        "With the remaining budget, submit a valid tested candidate using "
        "the available submit tool. Follow the benchmark's rules."
    )
