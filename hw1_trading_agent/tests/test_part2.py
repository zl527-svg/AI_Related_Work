"""Part 2: the trained agent works again."""
import config
from run import evaluate, train


def test_agent_is_profitable():
    results = evaluate(train(config.STUDENT_ID), config.STUDENT_ID)
    assert results["mean_score"] >= 80
