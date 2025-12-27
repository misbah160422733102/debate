import unittest
from nodes.memory_node import MemoryNode
from nodes.logger_node import Logger


class TestMemory(unittest.TestCase):
    def test_memory_updates(self):
        m = MemoryNode(Logger())
        m.update(1, "Scientist", "Hello")
        self.assertEqual(len(m.memory["turns"]), 1)


if __name__ == "__main__":
    unittest.main()
