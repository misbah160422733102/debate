from nodes.memory_node import MemoryNode
from nodes.logger_node import Logger


def test_memory_updates():
    m = MemoryNode(Logger())
    m.update(1,"Scientist","Hello")
    assert len(m.memory["turns"]) == 1
