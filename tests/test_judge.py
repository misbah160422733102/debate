from nodes.judge_node import JudgeNode
from nodes.logger_node import Logger


def test_judge_output():
    j = JudgeNode(Logger())
    memory = {"turns": [], "summary": ""}
    verdict = j(memory)
    assert "winner" in verdict
