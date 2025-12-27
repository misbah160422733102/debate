import argparse
import time
from nodes.user_input_node import UserInputNode
from nodes.agent_node import AgentNode
from nodes.memory_node import MemoryNode
from nodes.rounds_controller import RoundsController
from nodes.judge_node import JudgeNode
from nodes.logger_node import Logger

import random


def load_persona(path):
    with open(path, "r") as f:
        return f.read()


def simple_llm(prompt):
    # Placeholder mock LLM to keep offline. Replace with real client later.
    responses = [
        "Regulation ensures public safety and prevents catastrophic misuse.",
        "Overregulation historically slows down innovation and reduces societal benefit.",
        "AI systems need controlled deployment in high-risk fields.",
        "Ethical frameworks emerge naturally without government restriction."
    ]
    return random.choice(responses)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed", type=int, default=None)
    parser.add_argument("--log-path", type=str, default=None)

    args = parser.parse_args()

    if args.seed is not None:
        random.seed(args.seed)

    logger = Logger(args.log_path)

    topic = input("Enter topic for debate: ").strip()

    user_node = UserInputNode(logger)
    topic_state = user_node({"topic": topic})

    memory = MemoryNode(logger)
    judge = JudgeNode(logger)
    rounds = RoundsController(logger)

    agentA = AgentNode(
        "Scientist",
        load_persona("persona_templates/scientist.txt"),
        simple_llm,
        logger
    )

    agentB = AgentNode(
        "Philosopher",
        load_persona("persona_templates/philosopher.txt"),
        simple_llm,
        logger
    )

    print("Starting debate between Scientist and Philosopher...")

    while True:
        turn = rounds.next_turn()

        if turn == "END":
            break

        memory_slice = memory.get_slice_for_agent(turn)

        if turn == "AgentA":
            text = agentA({"topic": topic_state["topic"]}, memory_slice)
            memory.update(rounds.round, "Scientist", text)

            print(f"[Round {rounds.round}] Scientist: {text}")
        else:
            text = agentB({"topic": topic_state["topic"]}, memory_slice)
            memory.update(rounds.round, "Philosopher", text)

            print(f"[Round {rounds.round}] Philosopher: {text}")

        rounds.advance()

    verdict = judge(memory.memory)

    print("\n[Judge] Summary of debate:")
    print(verdict["summary"])
    print(f"[Judge] Winner: {verdict['winner']}")
    print(f"Reason: {verdict['reason']}")


if __name__ == "__main__":
    main()
