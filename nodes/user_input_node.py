class UserInputNode:
    def __init__(self, logger):
        self.logger = logger

    def __call__(self, state):
        topic = state["topic"].strip()

        if len(topic) < 10:
            raise ValueError("Topic must be at least 10 characters")

        result = {"topic": topic}

        self.logger.log("UserInputNode", state, result)

        return result
