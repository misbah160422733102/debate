class MemoryNode:
    def __init__(self, logger):
        self.memory = {"turns": [], "summary": ""}
        self.logger = logger

    def update(self, round_num, agent, text):
        entry = {
            "round": round_num,
            "agent": agent,
            "text": text,
            "meta": {}
        }

        self.memory["turns"].append(entry)

        self.logger.log("MemoryNode.update", {"round": round_num}, self.memory)

    def get_slice_for_agent(self, agent):
        # basic relevant context
        return self.memory["turns"][-3:]
