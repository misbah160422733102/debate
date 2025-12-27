import unittest
from nodes.rounds_controller import RoundsController
from nodes.logger_node import Logger


class TestTurns(unittest.TestCase):
    def test_turn_sequence(self):
        rc = RoundsController(Logger())
        seq = [rc.next_turn() for _ in range(8)]
        self.assertEqual(
            seq,
            ['AgentA', 'AgentB', 'AgentA', 'AgentB',
             'AgentA', 'AgentB', 'AgentA', 'AgentB']
        )


if __name__ == "__main__":
    unittest.main()
